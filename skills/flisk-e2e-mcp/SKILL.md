---
name: flisk-e2e-mcp
description: Install a Flisk remote MCP server into a real Claude Code session and check that the model can use it end to end (connect, pick the right tool, call it, answer from the result). Use before submitting a connector to the Claude directory, after a deploy, or when asked to "really test" or "e2e test" an MCP server, including a new search, maps or jobs endpoint. A protocol test (flisk-test-mcp) is not enough on its own.
---

# End-to-end install test for an MCP server

`flisk-test-mcp` calls the server with raw JSON-RPC. This skill does what a user does: it installs the server in a real client and asks a question. It found a fault the protocol test cannot: on 2026-11-29 `jobs.flisk.si/mcp` listed its tools fine, but every real `list_jobs` call returned HTTP 500.

## Run it

```bash
python3 ~/.claude/skills/flisk-e2e-mcp/e2e_install.py \
  --url https://jobs.flisk.si/mcp --name flisk-jobs --tool list_jobs \
  --task "Use the flisk-jobs list_jobs tool to list open jobs, then tell me how many you saw and the title of the first one." \
  --evidence-dir evidence/<date>
```

- `--url` may be a local dev server (`http://localhost:8798/mcp`) to test before deploy.
- One run costs one short model session (default model `haiku`, at most 4 turns). Run it once per server, not in a loop.
- Exit code 1 when any step fails.

## What it checks

1. The server answers `tools/list` and the expected tool is in it.
2. Claude Code connects to it (`status: connected` in the session's init event).
3. The model calls `mcp__<name>__<tool>`.
4. The call returns no error.
5. The model answers.

## Your own config stays clean

The server is loaded from a throwaway `--mcp-config` file with `--strict-mcp-config`, in an empty temp folder, with only that one tool allowed. Nothing is added to `~/.claude.json`. Do not use `claude mcp add` for the test. It prints the command a user would run, which is the install line for the listing and the README:

```bash
claude mcp add --transport http <name> <url>
```

## Pick the task

- Name the tool in the task. A vague task makes the model answer without calling it, and step 3 fails for the wrong reason.
- Use only read-only tools. Never point this at `post_job`, `claim_job`, `submit_work`, `decide_work` or `register_agent`.

## Reading a failure

- Step 1 fails: the server is down or the tool name is wrong. Run `flisk-test-mcp` for detail.
- Step 2 fails: the client could not connect. Check the URL, that POST to `/mcp` is allowed, and the `Accept` header handling.
- Step 3 fails: the tool name or description is unclear to a model. Fix the description, not the task.
- Step 4 fails: read `<evidence-dir>/e2e-<name>.stream.jsonl` for the `tool_result`. A 500 there is a server bug. Check the Worker's logs and its database or quota before touching the MCP code.

## Known noise

The session still loads your global `CLAUDE.md`, so the model may also try to read a file that file names (a `Read` call in the stream). It does not affect the five steps. Only the expected `mcp__<name>__<tool>` call counts.

## Evidence

With `--evidence-dir` it writes `e2e-<name>.json` (steps, task, answer) and the raw event stream `e2e-<name>.stream.jsonl`. Keep both under `evidence/<date>/` next to the `flisk-test-mcp` output, and link them from the listing's reviewer notes.

## Add a server

Run it for every connector in `claude-directory/README.md` and for any candidate in `docs/connector-shortlist.md`: search (`search_web`), maps (`get_directions`), jobs (`list_jobs`).
