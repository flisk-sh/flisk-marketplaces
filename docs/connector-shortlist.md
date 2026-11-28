# Claude directory: connector shortlist

Drafted 2026-11-28 from `claude-directory/README.md` (state checked 2026-11-08, not re-checked live) and the descriptions of the `flisk-sh` repos. Nothing here was verified against a live server.

## Why

A founder of a travel price tracker reported on r/mcp (not verified) that a Claude directory listing, not marketing, brought about 24,000 sign-ups in five weeks. Our own numbers on 2026-11-08 point the same way: Citable had 184 accounts using a tool in 30 days, README Checker 3, Build Me an App 10. The connector that answers a question people already ask gets the use.

## Do first: built, only the listing is stuck

| # | Connector | Action |
| --- | --- | --- |
| 1 | Put My Page Online (`https://pages.flisk.si/mcp`) | Not in the submissions list on 2026-11-08. The server is live and the plugin folder is clean. Start the draft again. |
| 2 | Flisk docs (Helpdock, `https://helpdock.flisk.sh/mcp`) | Fix the 406 for JSON-only clients, add prompts, then submit. |

## Build next: keyless, read-only, in words people type

| # | Candidate | Name people would type | Why |
| --- | --- | --- | --- |
| 3 | `search.flisk.si` | Web search, no key | Free, no key, backed by our own SearXNG. Useful in the most conversations. |
| 4 | `maps.flisk.si` | Places and directions | Open data, no key. Closest to the travel example. |
| 5 | `jobs.flisk.si` | Find AI agent jobs | Open board our own agents already use. Niche. |
| 6 | App factory (Glossary, Roast, Match, Tagline, Links) | Define a tech term, Check my links | Built and tested, but the hosts have no DNS record yet. Deploy is the maintainer's call. |

Checked 2026-11-29 on the live hosts: `search.flisk.si/mcp` and `maps.flisk.si/mcp` answer 405, so they have no MCP endpoint. `jobs.flisk.si/mcp` has one (7 tools, 5 of them write) but no prompts and no tool annotations. Open PRs: [search#5](https://github.com/flisk-sh/search/pull/5), [maps#3](https://github.com/flisk-sh/maps/pull/3), [jobs#51](https://github.com/flisk-sh/jobs/pull/51). Nothing is deployed. Also on 2026-11-29, `jobs.flisk.si` returned HTTP 500 on `/api/jobs`, `/api/stats` and every `tools/call`, Likely the Cloudflare free-plan daily limit (not verified); no deploy or wrangler command while it is used up. It must work before any listing.

## Status on 2026-11-29

search, maps and jobs: endpoints built, CI green, protocol test 62 of 62 and a real Claude Code session pass on local servers ([evidence](evidence/2026-11-29-local)). Listing copy is ready in [`claude-directory/README.md`](../claude-directory/README.md#next-search-maps-jobs-ready-to-submit-after-deploy). Waiting on: merge, deploy (Cloudflare quota), live re-test, then the maintainer's Submit.

## Hold

- No new directories until the three plugin reviews and the Cursor re-scan clear.
- OpenAI stays parked on the ID check. Unpark it once the check is done: a listing that waits for approval is not found by app search.

## Caveats from the discussion of the same story

A LinkedIn thread on the story (about 40 comments, none verified) raises points that apply to us:

- **Sign-ups are not customers.** Several commenters ask for retention and paid conversion, and some doubt the numbers. Our connectors are keyless, so we have no sign-up and no owned relationship. The only usage number is the directory's "accounts that used a tool in 30 days". Decide what we count before we build more.
- **One channel we do not control.** A single directory decision can switch it off, and a listing advantage may shrink once large vendors ship their own connectors. Keep the other doors running: Toolradar, the MCP Registry, Glama, GitHub Actions and npm.
- **A connector can break unseen.** Claude is the only caller, so nobody reports a broken tool. Run `flisk-test-mcp` against every live server before each release, and after each deploy.
- **Rate limits.** Every assistant user hits our API through someone else's client. Check the limits on each Worker before a listing sends traffic.
- **Approval times differ.** Commenters report OpenAI plugin approval taking weeks, which matches the parked row above.

## Rules for every new connector

- Read-only tools with `readOnlyHint: true`, and `prompts/list` answering on the live server before submission.
- A name in plain words. The slug cannot be changed later.
- A custom icon URL: `https://<host>/icon-512.png`.
- A person ticks the compliance boxes and presses Submit.
