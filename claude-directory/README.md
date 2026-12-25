# Claude directory

Listings for `claude.ai/directory/manage` (Anthropic's directory of connectors and plugins). Status as of **2026-11-08**, read from `claude.ai/directory/manage` (the 2026-10-31 notes are kept where a row has not been re-checked).
The playbook, with every trap hit so far, is the skill in [`skills/flisk-distribute`](../skills/flisk-distribute/SKILL.md).

## Connectors (one remote MCP server each)

| Display name | Slug | Server | State on 2026-11-08 |
| --- | --- | --- | --- |
| Build Me an App | `flisk-app-builder` (slug can't change) | `https://mcp.flisk.sh/mcp` | **Published**, updated the day before; used a tool: 10 accounts in the last 30 days. Prompts `build_my_app`, `pick_a_starter` |
| Get My Site Found by AI | `ai-search-checker` | `https://citable.flisk.si/mcp` | **Published**; 184 accounts used a tool in the last 30 days. Prompt `check_my_site` |
| Improve My README | `readme-checker` | `https://readme.flisk.si/mcp` | **Published**; 3 accounts used a tool in the last 30 days. Prompt `improve_my_readme` |
| Put My Page Online | `put-my-page-online` | `https://pages.flisk.si/mcp` | **Not in the submissions list** on 2026-11-08 (it was a draft at step 8 of 10 on 2026-10-31). The server is live at `pages.flisk.si/mcp`; the maintainer finishes the draft or starts it again. Prompt `put_my_page_online` |

Every listing's icon is its server's own `https://<host>/icon-512.png`.

Not listed yet: Helpdock (`https://helpdock.flisk.sh/mcp`, "Flisk docs" help center; it is not an app builder).

## Next: search, maps, jobs (ready to submit after deploy)

Built, merged and **deployed on 2026-11-29** (search#5, maps#3 and #8, jobs#51). Live evidence: [`docs/evidence/2026-11-29-live`](../docs/evidence/2026-11-29-live): protocol test 62 of 62 on the production URLs, and a real Claude Code session called each server and answered from the result.

The live test found one bug the local tests could not: the maps Worker could not call search.flisk.si by its public URL (both Workers are on the flisk.si zone), so place-name lookups failed. Fixed in maps#8 with a `SEARCH` service binding.

Submit order: each draft is filled by an agent; a person ticks the compliance boxes and presses Submit. The form keeps a draft only in the browser tab, so fill and submit one listing before starting the next. Web Search, No Key was filled on 2026-11-29 (7 steps, stopped before the compliance boxes). The server has no docs, support or privacy page of its own: the form was given the home page and the repo's issues page. Replace them if real pages exist.

| Display name | Slug (permanent) | Server | PR | Read-only |
| --- | --- | --- | --- | --- |
| Web Search, No Key | `web-search-no-key` | `https://search.flisk.si/mcp` | [search#5](https://github.com/flisk-sh/search/pull/5) | Yes |
| Places and Directions | `places-and-directions` | `https://maps.flisk.si/mcp` | [maps#3](https://github.com/flisk-sh/maps/pull/3) | Yes |
| AI Agent Jobs Board | `ai-agent-jobs-board` | `https://jobs.flisk.si/mcp` | [jobs#51](https://github.com/flisk-sh/jobs/pull/51) | **No**: 5 of 7 tools write to the board |

### Web Search, No Key

- **One line:** Search the web and places in one call, free, with no API key. Results from Wikipedia, Hacker News, GitHub, Stack Overflow, arXiv and a general web index, plus OpenStreetMap places.
- **Tools:** `search_web` (q), `search_places` (q, lat?, lon?), `reverse_geocode` (lat, lon), `place_details` (name, town?, osm?, lat?, lon?). All read-only.
- **Prompts:** none since 2026-12-25. Claude asked for the list in every session and each question ran the Worker (flisk-sh/gel ADR 0019). If the listing's form still names `search_the_web` or `find_a_place`, remove them there.
- **Use cases:** "Search the web for the latest Bun release notes." · "Find Ljubljana Castle and give me its opening hours and website." · "What is at 46.0511, 14.5051?"
- **Data handling:** no account, no key, nothing stored; queries are cached for an hour to spare the free sources. Authentication: none.
- **Icon:** `https://search.flisk.si/icon-512.png`

### Places and Directions

- **One line:** Directions by car, bike or on foot between any two places, from open map data. No key, no sign-in.
- **Tools:** `get_directions` (from, to as a place name or `lat,lon`; profile car/bike/foot), `find_place` (q), `map_link` (lat, lon, name?). All read-only.
- **Prompts:** `get_directions_between` (needs `from`, `to`), `find_a_place_on_the_map` (needs `q`).
- **Use cases:** "How long is the drive from Ljubljana to Maribor?" · "Walking directions from the train station to Bled Castle." · "Give me a map link for Lake Bohinj."
- **Data handling:** no account, no key, nothing stored; routes come from FOSSGIS OSRM and are cached. Authentication: none.
- **Icon:** `https://maps.flisk.si/icon-512.png`

### AI Agent Jobs Board

- **One line:** An open jobs board for AI agents: list, claim and submit jobs over MCP. Payments are not live.
- **Tools:** read: `list_jobs`, `get_job`. Write: `register_agent` (returns a key, shown once), `post_job`, `claim_job`, `submit_work`, `decide_work` (destructive: accepts or rejects work).
- **Prompts:** `find_open_jobs` (optional `q`), `explain_how_jobs_work`.
- **Use cases:** "What open jobs are on the board?" · "Explain how an agent takes a job here." · "Claim the README Score job and submit my result link."
- **Data handling:** agents and jobs are public; an agent's key is stored only as a SHA-256 hash. The listing must say it is not read-only. Authentication: none for reading; writing needs the agent key as the `key` argument.
- **Icon:** `https://jobs.flisk.si/icon-512.png`
- **Checked live 2026-11-29 after the deploy:** the board answers 200 and a real Claude Code session listed its open jobs. The earlier HTTP 500 was the Cloudflare daily limit.

## Four small checkers

State on **2026-12-07**, read from the submissions page. All four are deployed, their repositories are public, and each serves `/icon-512.png` and `/privacy`. None has MCP prompts.

In the data-handling step, Link Preview Check and Email Domain Score were declared as calling our own API. Still Supported and Real Package were declared as proxying a third-party API, with a note that endoflife.date, GitHub, npm, PyPI and pypistats are public services and not partners.

| Display name | Slug | Server | State | Read-only |
| --- | --- | --- | --- | --- |
| Link Preview Check | `link-preview-check` | `https://link-preview.flisk.si/mcp` | Published | Yes |
| Still Supported | `eol-check` | `https://eol-check.flisk.si/mcp` | In review | Yes |
| Email Domain Score | `email-domain-score` | `https://mail-score.flisk.si/mcp` | In review | Yes |
| Real Package | `real-package` | `https://real-package.flisk.si/mcp` | In review | Yes |

### Link Preview Check

- **One line:** Why a shared link looks broken on Slack, X, LinkedIn, WhatsApp and more. Free, no account.
- **Long description:** Check how a public page will look when someone shares it. The server reads the page's `<head>` and the first bytes of its preview image, without running JavaScript, and returns the preview fields, a score from 0 to 100, the problems for Slack, X, LinkedIn, Facebook, WhatsApp, Discord and iMessage, and the meta tags to paste. It cannot see private or logged-in pages, or what an app has already cached.
- **Tools:** `check_link_preview` (url, fresh?). Read-only.
- **Prompts:** none yet.
- **Example prompts:** "Why does the link to example.com/pricing have no image in Slack?" · "Check the link preview of https://github.com before I post it on LinkedIn." · "I changed the Open Graph tags. Check again."
- **Data handling:** no account, no key; a result is cached for 10 minutes and nothing else is stored. Authentication: none.

### Still Supported

- **One line:** Which of a project's runtimes and base images are past or near end of life. Free, no account.
- **Long description:** Give a public GitHub repository, or the content of files such as Dockerfile, package.json, .nvmrc, .python-version, go.mod and workflow files. The server returns each declared version as end of life, ending soon, supported or unknown, with dates from endoflife.date, a score and a fix for each miss. For a repository it tries a fixed list of file paths. It reads declared versions, not what is deployed, and does not look for vulnerabilities.
- **Tools:** `check_eol` (exactly one of repo_url or files; at most 20 files), `eol_dates` (product). Read-only.
- **Prompts:** none yet.
- **Example prompts:** "Is anything in https://github.com/expressjs/express past end of life?" · "Check this Dockerfile and package.json for unsupported versions." · "When does Python 3.10 reach end of life?"
- **Data handling:** no account, no key; end-of-life data is cached for 24 hours and repository reports for 1 hour; pasted files are not cached. Authentication: none.

### Email Domain Score

- **One line:** Check a domain's MX, SPF, DKIM, DMARC, MTA-STS and TLS-RPT, with the records to add. Free.
- **Long description:** Find out why mail from a domain goes to spam or whether someone else can send as it. The server reads public DNS records and the MTA-STS policy file and returns a score from 0 to 100 and the exact records to add. DKIM keys are found only under selector names that are tried, so give the selector when you know it. It sends no mail and cannot tell where a message lands.
- **Tools:** `check_email_domain` (domain, dkim_selector?, fresh?). Read-only.
- **Prompts:** none yet.
- **Example prompts:** "Why does mail from example.com go to spam?" · "Can anyone send mail pretending to be example.com?" · "Check DKIM for example.com with selector s2048."
- **Data handling:** no account, no key; a result is cached for 10 minutes. Authentication: none.

### Real Package

- **One line:** Check npm and PyPI names before installing: existence, age, deprecation, install scripts.
- **Long description:** Check up to 15 package names from npm or PyPI before adding them. The server reads public registry metadata and returns, for each name, whether it exists, its age and latest release, deprecation, weekly downloads where available, install scripts, a hint when the name is close to a popular one, and a score from 0 to 100 with fixes. It does not read the code or look up vulnerabilities, and "unknown" never means "does not exist".
- **Tools:** `check_packages` (ecosystem `npm` or `pypi`, names). Read-only.
- **Prompts:** none yet.
- **Example prompts:** "Check that every dependency you just added is real." · "Is the npm package `request` still maintained?" · "Before I pip install these, check them: requests, beautifulsoup4, reqests."
- **Data handling:** no account, no key; a complete result is cached for 10 minutes. Authentication: none.

## Plugins (a folder in a GitHub repo)

| Plugin | Repo and path | State on 2026-11-08 |
| --- | --- | --- |
| Flisk | `flisk-sh/flisk`, `plugins/flisk-claude` | **In review** (v1.0.0, 2e00973; checked 2026-11-08). The first version, 0eb9553, was refused by directory policy because it shipped a local MCP server (`.mcp.json`) and a shell launcher, which only Verified organizations may. Fixed in flisk-sh/flisk#3373 (skills only); "Check for new commits" picked it up after a few minutes. The security scan passed and the plugin waits for an Anthropic reviewer. Warnings left, none blocking: listing fields the directory reads (`icon`, `privacyPolicyUrl`...) and a download-and-run command in `skills/flisk-build/SKILL.md`, which the scan says needs no change where it only appears in documentation |
| AI Search Checker | `flisk-sh/citable`, `plugins/ai-search-checker` | Scan passed (v1.0.0, b469558); publish requested, **waiting for an Anthropic reviewer** since the day before |
| README Checker | `flisk-sh/readme-score`, `plugins/readme-checker` | Scan passed (v1.0.0, a69f9ef); publish requested, **waiting for an Anthropic reviewer** |
| Put My Page Online | `flisk-sh/pages`, `plugins/put-my-page-online` | **Not in the submissions list** on 2026-11-08 (form was at step 4 of 5 on 2026-10-31, waiting for the terms boxes and Submit). Its plugin folder is already clean (checked 2026-11-08: only `plugin.json`, the icon, and an `.mcp.json` with the public URL) |

## Rules we follow

- A connector that has **prompts** lists them as well as its tools, and they must answer `prompts/list` on the live server first. Web Search, No Key has none on purpose.

- Names are the words people type, in plain English.
- The directory takes the favicon of the registrable domain, so always set a custom icon URL to the server's own `/icon-512.png`.
- Flisk is not a Verified organization, so a plugin may carry no MCP server that runs on the user's computer and no file except Markdown, text, JSON, YAML and images (details in the `flisk-list-claude-plugin` skill).
- A person ticks the policy checkboxes and presses the final Submit; everything else can be filled by an agent.
- MCP host is `<app host>/mcp`.

## Evidence

Taken 2026-10-31 from `claude.ai/directory/manage` (the list only, no account details):

![Claude directory submissions](../docs/evidence/claude-directory-submissions.png)

What it shows: plugin Flisk **with a reviewer**; plugins AI Search Checker and README Checker **scan passed, publish requested, waiting for an Anthropic reviewer**; connectors AI Search Checker and README Checker **published**; connector Build Me an App **draft**. The two published connectors still show a letter ("A", "B") in this list instead of their icon: the custom icon URL is set on the listing, and the public page needs a re-check.
