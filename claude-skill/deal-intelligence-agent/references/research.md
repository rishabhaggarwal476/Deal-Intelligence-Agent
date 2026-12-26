# Research

## Dates

Default: the last 14 completed days in India time. Any other past period works the same way. Both end dates count, and the end date must be a completed day.

Include a deal by its first public announcement from the company, an investor or the buyer. Also record an earlier press report from filings, a week-only date ("day not given"), and whether the deal is proposed, signed or completed. Exclude rumours.

**Point in time.** For a past period, the recommendation uses only sources published by its end date. Anything later goes under `later` and never changes the rating. An undated source is unverified unless a dated one supports it.

## Scope

Indian companies, plus overseas companies with substantial Indian operations or R&D, flagged. A founder's origin or Indian investors alone are not enough: list those as unresolved. All stages from pre-seed to growth, private equity, strategic investment, debt, secondaries, acquisitions and buyouts.

- **Healthcare and life sciences:** drugs, biotech, clinical research, contract manufacturing, devices, diagnostics, care delivery, digital health, surgical robotics
- **AI:** enterprise workflows, agents, vertical software, industrial and healthcare AI, models, infrastructure, data, physical AI
- **Deep tech:** semiconductors, photonics, sensors, robotics, advanced manufacturing, space, defence, energy, nuclear, quantum, materials, instruments

## Order of work

1. Read criteria, sources, watchlists, past deals, team entries and enabled connections. Reuse research saved under 30 days ago if it has sources; say that you did.
2. Check **every active source** in the dashboard, high priority first
3. Search each sector separately, then acquisitions, then debt and small rounds. Never limit research to the listed sources.
4. Open a company or press source for every potential miss and every scored pass
5. A second pass on any sector that looks thin, then the watchlists

Send several searches together where possible. One press release repeated by five outlets is one source.

## Sources

The dashboard lists starting sources and whatever the team added. A record in `sources` with the same ID replaces the starting one. Skip those paused or archived. A source is a news, announcements or portfolio page, not one article.

For each active source, save a `sourceChecks` record:

| What happened | `result` |
|---|---|
| Opened, and gave deals for the period | `ok` |
| Opened, with no eligible deals | `zero` |
| Did not open, or errored | `failed` |
| Needs a login, payment or permission | `blocked` |

If a page opened but does not reach back to the period, use `zero` and say so in `error`, then search for that publisher by name and period. Never report a failure as "no deals". Never bypass a paywall or restriction. Paid databases are used only through the team's own access or export.

A tracker's date is not enough. Confirm when the deal was announced, because lists often show another month.

## Deals the team added

Read `manual` before matching.

- **lead:** research it. If confirmed and in the period, save a deal with `fromManual`. If not confirmed, leave it as a lead and say so.
- **verified:** include it with `fromManual`, keeping their facts and links. Add yours beside them.
- **linked** or **merged:** it adds evidence or corrections to `dealId`. Never count it again. Leave `override` alone; the page shows it over your version.

Never edit or delete the entry itself.

## Figures

Keep the original currency. Give a dollar figure only if a source did, or a dated exchange rate supports it. Never add currencies together. Keep equity, debt, acquisitions, grants and fund launches apart. Never infer valuation from round size. Watch for articles that call the amount raised the valuation.

## Duplicates

Run `deal_tools.py match`. It compares company, aliases, website, source links, date, stage and amount, with saved deals and team entries. Two announcements of one event are one deal with two sources. A new round, extension or tranche is separate. Link a closing update to the original. Flag uncertain matches. When periods overlap, update the existing deal and keep its ID: `newIds` lists only deals not in an earlier review.

## Coverage

Late information about a finished period goes in a new version of that review, never into the old one.

Record mentions, duplicates, exclusions with reasons, unresolved cases, and deals with two independent sources. Rate each sector **High**, **Moderate** or **Limited** and say why. A long list is not proof of completeness.
