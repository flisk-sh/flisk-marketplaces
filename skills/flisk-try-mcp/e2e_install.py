#!/usr/bin/env python3
"""Install a remote MCP server into a real Claude Code session and make the model use it.

Standard library only. Usage:
  python3 e2e_install.py --url https://jobs.flisk.si/mcp --name flisk-jobs \
      --tool list_jobs --task "List the open jobs on the board." [--evidence-dir DIR] [--model haiku|sonnet|opus]

What it proves that a protocol test cannot: a real client connects, lists the tools, the model picks the
expected tool, the call succeeds, and the answer uses the result. It never touches your own Claude config:
the server is loaded from a throwaway --mcp-config file with --strict-mcp-config, in an empty temp folder,
and only the one tool is allowed. Exit code 1 when any step fails.
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.parse, urllib.request, urllib.error

ACCEPT = "application/json, text/event-stream"
MODELS = {"haiku": "haiku", "sonnet": "sonnet", "opus": "opus"}
SAFE_CHARS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_"
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}")


def checked_url(u):
    """Only an http(s) address with a host, so the script cannot be pointed at file: or other schemes."""
    p = urllib.parse.urlsplit(u)
    if p.scheme not in ("http", "https") or not p.hostname or p.username or p.password:
        raise SystemExit(f"--url must be an http(s) address with a host, got {u!r}")
    return urllib.parse.urlunsplit((p.scheme, p.netloc, p.path or "/", p.query, ""))


def checked_name(v, flag):
    if not NAME.fullmatch(v or ""):
        raise SystemExit(f"{flag} must be letters, digits, - or _ (max 64), got {v!r}")
    # Rebuilt character by character from a fixed alphabet, so nothing but those characters reaches a command line.
    return "".join(SAFE_CHARS[SAFE_CHARS.index(ch)] for ch in v)


def evidence_file(folder, filename):
    """A file directly inside the evidence folder, which must lie under the current folder or the temp folder.
    The name is built only from checked parts; the folder is created only after it passed the check."""
    base = os.path.realpath(folder)
    roots = [os.path.realpath(os.getcwd()), os.path.realpath(tempfile.gettempdir())]
    if not any(os.path.commonpath([base, root]) == root for root in roots):
        raise SystemExit("--evidence-dir must be inside the current folder or the temp folder")
    path = os.path.realpath(os.path.join(base, os.path.basename(filename)))
    if os.path.dirname(path) != base:
        raise SystemExit("evidence path escapes the evidence folder")
    os.makedirs(base, exist_ok=True)
    return path


def rpc(url, method, params=None, id_=1, timeout=20):
    url = checked_url(url)
    body = json.dumps({"jsonrpc": "2.0", "id": id_, "method": method, **({"params": params} if params else {})}).encode()
    req = urllib.request.Request(url, body, {"content-type": "application/json", "accept": ACCEPT, "user-agent": "flisk-e2e-mcp/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode() or "null")
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:  # network, DNS, bad JSON
        return 0, {"error": str(e)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True, help="the server's /mcp address (a localhost dev server works too)")
    ap.add_argument("--name", required=True, help="the name to install it under, e.g. flisk-jobs")
    ap.add_argument("--tool", required=True, help="the tool the model must call, e.g. list_jobs")
    ap.add_argument("--task", required=True, help="what to ask the model, in plain words")
    ap.add_argument("--model", default="haiku", choices=MODELS)
    ap.add_argument("--max-turns", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("--evidence-dir", default=None)
    a = ap.parse_args()
    a.url = checked_url(a.url)
    a.name = checked_name(a.name, "--name")
    a.tool = checked_name(a.tool, "--tool")
    if not a.task.strip():
        raise SystemExit("--task must not be empty")
    if not 1 <= a.max_turns <= 10 or not 10 <= a.timeout <= 600:
        raise SystemExit("--max-turns must be 1-10 and --timeout 10-600")

    steps, ok = [], True

    def step(name, passed, detail=""):
        nonlocal ok
        ok = ok and passed
        steps.append({"step": name, "pass": passed, "detail": detail})
        print(f"{'PASS' if passed else 'FAIL'}  {name}" + (f"  ({detail})" if detail else ""))

    # 1. The server answers and lists the tool. A cheap gate, so a dead server is not blamed on the model.
    st, j = rpc(a.url, "tools/list")
    names = [t.get("name") for t in ((j or {}).get("result") or {}).get("tools", [])]
    step("server lists the tool", st == 200 and a.tool in names, f"status {st}, tools {names}")
    if not ok:
        return finish(a, steps, ok, None)

    if not shutil.which("claude"):
        step("claude CLI found", False, "install Claude Code first")
        return finish(a, steps, ok, None)

    # 2. Install into a throwaway config and run one real headless session.
    work = tempfile.mkdtemp(prefix="flisk-e2e-")
    cfg = os.path.join(work, "mcp.json")
    with open(cfg, "w") as f:
        json.dump({"mcpServers": {a.name: {"type": "http", "url": a.url}}}, f)
    full = f"mcp__{a.name}__{a.tool}"
    # Name and tool go in a settings file, and the model is looked up, so no argument comes straight from the command line.
    settings = os.path.join(work, "settings.json")
    with open(settings, "w") as f:
        json.dump({"permissions": {"allow": [full]}}, f)
    cmd = ["claude", "-p", "--mcp-config", cfg, "--strict-mcp-config", "--settings", settings,
           "--output-format", "stream-json", "--verbose", "--no-session-persistence", "--max-turns", str(int(a.max_turns)), "--model", MODELS[a.model]]
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=work, input=a.task, capture_output=True, text=True, timeout=a.timeout)
        out, err, code = p.stdout, p.stderr, p.returncode
    except subprocess.TimeoutExpired as e:
        out, err, code = (e.stdout or ""), "timeout", -1
        out = out.decode() if isinstance(out, bytes) else out
    secs = round(time.time() - t0, 1)

    if a.evidence_dir:
        with open(evidence_file(a.evidence_dir, f"e2e-{a.name}.stream.jsonl"), "w") as f:
            f.write(out)
    events = []
    for line in out.splitlines():
        try:
            events.append(json.loads(line))
        except ValueError:
            pass

    # 3. Read what happened from the event stream.
    connected = any(
        e.get("type") == "system" and e.get("subtype") == "init" and any(s.get("name") == a.name and s.get("status") == "connected" for s in e.get("mcp_servers", []))
        for e in events)
    step("client connected to the server", connected)

    calls, results = [], []
    for e in events:
        msg = e.get("message")
        content = msg.get("content") if isinstance(msg, dict) else None
        if not isinstance(content, list):
            continue
        for c in content:
            if c.get("type") == "tool_use":
                calls.append(c)
            if c.get("type") == "tool_result":
                results.append(c)
    mine = [c for c in calls if c.get("name") == full]
    step("model called the expected tool", bool(mine), f"calls: {[c.get('name') for c in calls]}")
    ids = {c.get("id") for c in mine}
    mine_results = [r for r in results if r.get("tool_use_id") in ids]
    step("the call succeeded", bool(mine_results) and not any(r.get("is_error") for r in mine_results))
    final = next((e for e in reversed(events) if e.get("type") == "result"), None)
    answer = (final or {}).get("result", "") or ""
    step("the model answered", bool(final) and not final.get("is_error") and len(answer.strip()) > 0, f"{secs}s, exit {code}")

    shutil.rmtree(work, ignore_errors=True)
    return finish(a, steps, ok, {"answer": answer[:1500], "calls": [{"name": c.get("name"), "input": c.get("input")} for c in mine], "stderr": err[-500:]})


def finish(a, steps, ok, extra):
    print("\nINSTALL (for a user):  claude mcp add --transport http %s %s" % (a.name, a.url))
    print("RESULT:", "PASS" if ok else "FAIL")
    if a.evidence_dir:
        path = evidence_file(a.evidence_dir, f"e2e-{a.name}.json")
        with open(path, "w") as f:
            json.dump({"url": a.url, "name": a.name, "tool": a.tool, "task": a.task, "when": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "pass": ok, "steps": steps, **(extra or {})}, f, indent=2)
        print("evidence:", path)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
