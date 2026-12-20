#!/usr/bin/env bash
set -euo pipefail
base=https://axesistemas.com.br
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
agent='AXE-Portfolio-Release-Check/1.3'
fetch() { curl -fsS --max-time 30 --proto '=https' -A "$agent" "$@"; }
fetch -D "$tmp/headers" -o "$tmp/home" "$base/"
for header in content-security-policy strict-transport-security x-content-type-options x-frame-options referrer-policy permissions-policy; do
  grep -qi "^$header:" "$tmp/headers" || { echo "Missing $header"; exit 1; }
done
grep -qi 'AXE Sistemas' "$tmp/home"
fetch "$base/sitemap.xml" > "$tmp/sitemap"
python3 - "$tmp/sitemap" > "$tmp/urls" <<'PY'
import sys, xml.etree.ElementTree as ET
urls=[e.text for e in ET.parse(sys.argv[1]).iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
assert len(urls)==len(set(urls))==51
assert all(u.startswith('https://axesistemas.com.br/') for u in urls)
print('\n'.join(urls))
PY
while IFS= read -r url; do
  fetch -D "$tmp/route" -o /dev/null "$url"
  if [[ "$url" == */solucoes/* ]]; then
    grep -Fi "Link: <$url>; rel=\"canonical\"" "$tmp/route"
  fi
done < "$tmp/urls"
redirect=$(curl -sS --max-time 30 -A "$agent" -o /dev/null -w '%{redirect_url}' http://axesistemas.com.br/)
[[ "$redirect" == "$base/" ]]
for path in /README.md /tests/test_portfolio.py /scripts/build-pages.sh /nonexistent-axe-release-check; do
  code=$(curl -sS --max-time 30 -A "$agent" -o /dev/null -w '%{http_code}' "$base$path")
  [[ "$code" == 404 ]] || { echo "$path returned $code"; exit 1; }
done
echo "PASS: external HTTPS, headers, 51 routes, redirect and isolation"
