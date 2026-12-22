# Hosting

GitHub Pages serves `https://www.outagelabs.org` from `public/`. Every push to `main` runs `.github/workflows/deploy.yml`, which publishes that folder and then runs the smoke test. The Pages source must stay set to GitHub Actions.

**Everything in `public/` is public on the website.** The rest of the repo is not on the website, but the repo itself is public on GitHub.

## Domain and DNS

- The custom domain is set only in the repo's Pages settings. Actions deploys ignore a `CNAME` file, so there is none.
- OVH holds the registration and the DNS zone. DNS edits are made by a person in the OVH control panel.
- `www` is a `CNAME` to `outagelabs.github.io.`. Pointing it at the apex stops GitHub from issuing a certificate; that broke HTTPS until 2026-12-22.
- The apex `outagelabs.org` has `A` records for GitHub Pages, which redirects it to `www`.
- The zone also carries Google mail (`MX`) and has DNSSEC on. Before changing nameservers, copy every record and remove the DS record at OVH, or the site and email can both go down.

## Other sites

- **Bokete** (`outagelabs/bokete.github.io`) has no domain of its own, so GitHub serves it at `www.outagelabs.org/bokete.github.io/`, including its privacy and terms pages. Changing this domain or host affects those URLs.
- **Apagón** has its own domain, `www.apagonapp.com`.

## Reissuing the certificate

1. Fix DNS first.
2. Wait until `gh api repos/outagelabs/outagelabs.github.io/pages/health --jq .domain.is_https_eligible` prints `true`. GitHub caches the old record for up to an hour, and an empty response means the check is still running.
3. Remove and re-add the custom domain in the repo's Pages settings. `www` may be down briefly.
4. Wait for `gh api repos/outagelabs/outagelabs.github.io/pages --jq .https_certificate.state` to print `approved`, then turn on Enforce HTTPS.
5. Run `scripts/smoke.sh`. Cached HTTP responses can take about 10 minutes to start redirecting.
