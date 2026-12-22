#!/usr/bin/env bash
# Smoke-test the live site: status codes, redirects, valid HTTPS, certificate expiry.
# Usage: scripts/smoke.sh
set -uo pipefail
www=https://www.outagelabs.org
fail=0

check() { # url expected-status [expected-redirect-url]
  local url="$1" want="$2" want_loc="${3:-}" out rc got loc
  out=$(curl -sS -o /dev/null -m 10 --retry 2 -w '%{http_code} %{redirect_url}' "$url" 2>/dev/null); rc=$?
  read -r got loc <<<"$out"
  if [[ $rc -ne 0 || "$got" != "$want" || "$loc" != "$want_loc" ]]; then
    echo "FAIL $url: got $got $loc (curl exit $rc), want $want $want_loc"; fail=1
  else
    echo "ok   $url $got $loc"
  fi
}

check "$www/" 200
check "$www/index-es.html" 200
check "$www/style.css" 200
check https://outagelabs.org/ 301 "$www/"
check http://www.outagelabs.org/ 301 "$www/"
check https://outagelabs.github.io/ 301 "$www/"
# Bokete is a separate repo served under this domain.
check "$www/bokete.github.io/" 200
check "$www/bokete.github.io/privacy.html" 200
# Only public/ is published, not the rest of the repo.
for path in CLAUDE.md README.md docs/hosting.md scripts/smoke.sh; do
  check "$www/$path" 404
done

if openssl s_client -connect www.outagelabs.org:443 -servername www.outagelabs.org </dev/null 2>/dev/null |
  openssl x509 -noout -checkend $((14 * 86400)) >/dev/null 2>&1; then
  echo "ok   certificate valid for at least 14 more days"
else
  echo "FAIL certificate missing or expires within 14 days"; fail=1
fi

exit $fail
