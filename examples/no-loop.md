# SPIRAL

Analysed: 2026-12-23, commit 35da69a. Reviewed by: fresh Claude subagent (same model family). It agreed with the verdict; its two objections about the signal were checked and fixed.

## Verdict
**No loop worth building yet.** The repo is one static page (`index.html:4`) and one stylesheet, with a single commit. It stores no evidence that any result was good or bad, so there is nothing to learn from.

**Signal to start recording:** corrections to the published facts (address and opening hours, `index.html:4`). When one was wrong, fix it in its own commit with the prefix `fix(facts):` and say what was wrong, why (typo, holiday, change not passed on), since when, and who noticed (customer, staff or owner; no names). This needs no code.

Count it with `git log --oneline --grep='^fix(facts):'`. Today's value: 0. That means none recorded, not that the facts were always right. Leave out `--oneline` to read the causes and group them.

**Run this analysis again when** there are about three such corrections with the same cause, or when the site gains a form, an order function or generated content.

## Loops
None.

## Chain
No loops, so no chain.

## Rejected
- **Learn from wrong opening hours or address:** no correction is recorded; the history has one commit, 35da69a. This is the signal to start recording.
- **Learn from visitor behaviour:** the page has no analytics, form or script (`index.html:1-5`). The repo says it is "hosted as plain files" (`README.md:3`); whether the host keeps access logs is unknown. Page views alone would not show whether the page was right or wrong.
- **Learn from failed builds or tests:** there is no build, test or CI configuration in the repo.

## Log
| Date | Loop | Decision | Result |
|---|---|---|---|
| 2026-12-23 | None: record `fix(facts):` corrections first | proposed | |
