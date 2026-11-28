---
name: flisk-e2e-mcp
description: Do the whole job of putting a Flisk product into Claude, end to end - add a read-only MCP endpoint to the product, test it, open the PR, deploy it (only with the user's yes and a host that has quota), prove it in a real Claude Code session, prepare the Claude directory listing, and update the board. Use when asked to "make X a connector", "get X into Claude", "e2e" a product's MCP, or for search, maps or jobs.
---

# End to end: a product becomes a connector people find in Claude

"End to end" means every step below is done or explicitly handed to the user with the exact thing they must do. Do not stop at the code. Do not call a partial run e2e.

## 0. Gates before anything

- **Hosting quota.** Read the user's latest word on the host first. A Cloudflare free plan stops at a daily limit (Workers requests, D1 reads); once it is used, the product's own API returns 500 and a deploy or a D1 command makes it worse. If the user says Cloudflare is used up or off limits for today, make no deploy, no `wrangler` command, and no remote D1 call. Do every other step, and write the deploy as a ready-to-run item for when the quota resets or a different host is chosen. Never host on the user's Mac.
- **Already has an MCP?** `curl -s -X POST <host>/mcp -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'`. 405 means none. A 200 means upgrade it (annotations, prompts, icon), do not rebuild.
- **Read the repo's AGENTS.md.** Deploys and secrets are the user's call.

## 1. Build the endpoint

In a git worktree of the product repo (never the main checkout). Copy the handler pattern from `app-factory/src/mcp.js`: JSON-RPC 2.0 over POST, no sessions, `initialize`, `ping`, `tools/list`, `tools/call`, `prompts/list`, `prompts/get`, notifications 202.

- Tools are read-only with `readOnlyHint: true`, `destructiveHint: false`, a `title`, and a description on every argument. A tool that writes says so and carries the right hints.
- Two prompts at least, each naming the tool to call. Prompts are required by the directory.
- A real 512x512 PNG at `/icon-512.png` (check with `file`).
- A bad argument returns `isError: true` with a sentence. It never throws and never leaks a token.
- README section "Use it from Claude" with the URL, the tools, and `claude mcp add --transport http <name> <url>`.

## 2. Test it for real

1. The repo's own checks (`bun test`, `bunx wrangler@4 deploy --dry-run --outdir dist-worker`). Paste the real output tail.
2. Run the product locally (`bun run dev`) and run `flisk-try-mcp` against `http://localhost:<port>/mcp`. All five steps must pass and the model's answer must contain a real value from the tool.
3. A passing unit test with a fake fetch is not proof. The local run is.

## 3. PR

`git commit -s`, a body that ends with the Claude Code line, `gh pr create`, never merge. Bind the PR on the PR bar, then turn on Auto-fix.

## 4. Deploy (the user's call)

Ask once, name the host and the quota. After a yes, deploy, then run `flisk-try-mcp` against the live URL and `flisk-test-mcp` (add the server to `SERVERS` first). A live failure with the product's own API also failing is a quota or database problem, not an MCP bug.

## 5. Listing

Follow `flisk-list-claude-connector`. Fill everything; the user ticks the compliance boxes and presses Submit. The reviewer notes carry the evidence from steps 2 and 4. The listing says plainly if tools write.

## 6. Board

Update `claude-directory/README.md`, the distribution table in `README.md` and `docs/connector-shortlist.md` with the date and the PR or listing link. After the listing is published, record the directory's usage number 30 days later; that number is the point of the whole exercise.

## Report

End with a table: step, done / waiting on the user / blocked, and for each waiting step the exact action. Say what was not verified.
