# Toolradar

[Toolradar](https://toolradar.com) is a B2B software directory (11,700+ tools). A free editorial listing with a verified badge is offered; claims are reviewed in about 24 to 48 hours (from its own pages, 2026-10-31).

- Submit a new product: `https://toolradar.com/company/submit` (needs a sign-in: Google, LinkedIn or an email code, so **the user signs in**).
- Claim a product already listed: `https://toolradar.com/claim?tool=<slug>` (company email domain and role are checked).
- Why list: `https://toolradar.com/vendors`.

## State on 2026-11-30 (read from toolradar.com/company/submissions)

| Product | State |
| --- | --- |
| Flisk CLI (flisk.sh), Flisk demos (demo.flisk.sh) | Live, submitted 2026-10-25 |
| Pages (pages.flisk.si) | Live (`pages`), submitted 2026-10-31 |
| Citable (citable.flisk.si) | Live (`citable-1`), submitted 2026-10-31. Another, unrelated "Citable" is on Toolradar: not ours |
| README Score (readme.flisk.si) | Live (`readme-score`), submitted 2026-10-31 |
| Build Me an App (mcp.flisk.sh) | Closed as a duplicate ("This product is already on Toolradar"), no second listing wanted. The MCP server is covered by the Flisk CLI listing (`flisk.sh/mcp/` as an integration). Decision 2026-11-30: do not claim or resubmit |
| README Diagram (diagram.flisk.si) | Not approved 2026-11-29: "does not match our current listing criteria for software products". The note names nothing to change; resubmitting unchanged gets the same answer. Resubmit only if the product changes |
| Gardener (gardener.flisk.si) | Not approved 2026-11-29, same note. A meme image maker is not B2B software; same rule as README Diagram |

Resubmitting restarts the automatic check and a person reads it within ten business days. The 48 hour review is for verified vendors with a live listing and the badge on their site, not for resubmissions.

### History (2026-10-31)

Build Me an App was first submitted 2026-10-31. Auto-fill had named it "Flisk": corrected to "Build Me an App" before submitting, so it would not duplicate the Flisk CLI listing. Toolradar still matched it to an existing listing.

## How the form works (read from the real form)

- Start from the website URL and press **Auto-fill**: it fills name, tagline, description, who it is for, 3 to 5 features and pricing from the product's own site. The result was factual; check it, then **Submit for review**.
- **Limit: 2 submissions per hour.** A third shows "You're submitting too quickly".
- Submitting from a personal email (gmail) sends a confirmation email: reply from an address on the product's domain, or claim the profile with a company email, and the review starts. Clean listings from verified companies go live within minutes; others are read within ten business days.
- Optional: badge page URL and first-party facts for a richer listing (they ask for a link back to Toolradar).
- The sidebar has Submissions (status of each), Analytics, Reviews, Badges and Claude connection.

## Products to list (copy to paste)

| Product | URL | Tagline (≤ 60) | Category | Pricing | Logo |
| --- | --- | --- | --- | --- | --- |
| Flisk | https://flisk.sh | Build and run your whole app on your computer | Developer tools | Free, open source | `plugins/flisk/assets/logo.png` in flisk-sh/flisk |
| Build Me an App | https://mcp.flisk.sh | Say what app you want, get a plan and the commands | AI tools / Developer tools | Free | https://mcp.flisk.sh/icon-512.png |
| Put My Page Online | https://pages.flisk.si | Check your page, then share it as a free link | Website hosting | Free | https://pages.flisk.si/icon-512.png |
| Get My Site Found by AI | https://citable.flisk.si | Check if AI search can find and quote your site | SEO / AI search | Free | https://citable.flisk.si/icon-512.png |
| Improve My README | https://readme.flisk.si | Score your README out of 100 and fix it | Developer tools | Free | https://readme.flisk.si/icon-512.png |

**Description (paste, adapt per product):** what it does in the first sentence, who it is for, that it is free and needs no account, and what it does not do (the MCP servers only read, check or plan: nothing is stored). Plain words; no "AI-powered" filler.

**Company:** Flisk, https://flisk.sh. Use a company email on the flisk domain if one exists; otherwise the form may ask for proof of role.

## Keep the listings right from Claude (Connect Claude)

Toolradar has an MCP at `https://toolradar.com/api/mcp`. Create a key on `toolradar.com/company/connect` (the user does this; the key is shown once and is a secret: never put it in chat, a repo or a skill), then:

```bash
claude mcp add --scope user --transport http toolradar https://toolradar.com/api/mcp --header "Authorization: Bearer YOUR_KEY"
```

Then "update my Toolradar listing" runs `update_my_listing`: it reads the pricing page, shows what differs, and edits after the user agrees. It can edit only the live listings (Flisk CLI, Flisk demos, Pages, Citable and README Score as of 2026-11-30). It refuses marketing claims, rankings, scores and reviews. Set up on this Mac on 2026-10-31; a key pasted in chat once should be rotated.

## Auto-fill checks

Auto-fill is a starting point, not the final text. Before submitting, check each field against the product:
- The **name** must be the product's name, not the company's (it can read "Flisk" for the app builder).
- **Best for** must describe a real audience (it once read "Ops teams that outgrew spreadsheets" for a README tool).
- Empty **tagline** and **description** fields are not filled by Auto-fill for every site: fill them.

## Verified competitors (toolradar.com/company/competitors), state on 2026-11-29

15 verified pairs, a note published on every one ("Why choose <ours> over <theirs>": 3 reasons, best for, pricing difference).

| Product | Competitors (count) |
| --- | --- |
| Flisk CLI | Tilt, Skaffold, Garden, DevSpace, Okteto Dev (5) |
| Citable | AthenaHQ, Peec AI, Profound, SeenLens, MentionMachine, CoreTxt (6: alternatives page now shows) |
| Pages | Framer, Replit, deed.page, HTML Pub (4) |
| README Score | Readme.so (1) |
| Flisk demos | v0 (1) |

How the page behaves:
- **No digits in notes unless Toolradar can read them on the site.** A line with a number it cannot find is hidden ("Not shown: "7" is not on your website"). Numbers split across elements (`<b>7</b> crawlers`) are not found: write words instead.
- **Add a competitor** runs Toolradar's own check (same problem, same users, could replace). Rejected on 2026-11-29: HTML Viewer (tiiny.host) and GitHub Pages for Pages ("same company", since Pages is served on GitHub Pages), Score Dev for Flisk CLI, Bolt and Lovable for Flisk demos.
- Each competitor added becomes a new verified pair with an empty note: fill it the same day.
- Thresholds: the alternatives page shows from 6 competitors and is listed in search engines from 8.

## Prefix URLs on Toolradar (2026-11-29)

Every repo tool takes its address as a prefix, like Citable: `<host>/owner/repo`, `<host>/github.com/owner/repo` or `<host>/https://github.com/owner/repo` (live since 2026-11-29 on readme, diagram, gardener and ranker).

| Product | Toolradar | Prefix on the listing |
| --- | --- | --- |
| Citable | live, `citable-1` | feature line added 2026-11-29 (edit cmx2as23e0oof5qvr6yui4r48) |
| README Score | live, `readme-score` | feature line added 2026-11-29 (edit cmx2as0i60ooa5qvr0am5uqcm) |
| README Diagram | submitted 2026-11-29 via MCP `add_my_product`, not approved the same day (cmx2atxqr0otn5qvre9n8h5kp) | in description and features |
| Gardener | submitted 2026-11-29 via MCP, not approved the same day (cmx2au0ee0otu5qvrjessahuy) | in description and features |
| Flisk Ranker | not sent: "up to 2 tools per hour" limit hit; send again after an hour with the same copy | in description and features |
