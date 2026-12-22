# CLAUDE.md

Static website for Outage Labs Inc., a 501(c)(3) non-profit for civic technology. It presents two mobile apps, Apagón and Bokete. Plain HTML and CSS, with no build step. Only `public/` is published; keep everything else out of it.

Domain, DNS, HTTPS or deploy work: read `docs/hosting.md` first, then verify with `scripts/smoke.sh`.

## Editing pages

- `public/index.html` (English) and `public/index-es.html` (Spanish) are parallel. Make every change in both, including meta descriptions, then run `scripts/check_pages.py`.
- Keep the look: black and white, monospace, ASCII terminal. Reuse the borders and hard shadows in `public/style.css`.
- Section headers and the footer are drawn with box characters (`┌─┐`). Keep the edges aligned after changing their text.

## Agent skills

### Issue tracker

Issues and specs live as GitHub issues in `outagelabs/outagelabs.github.io`, managed with the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Default vocabulary: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.
