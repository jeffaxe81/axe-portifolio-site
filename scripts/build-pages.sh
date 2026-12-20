#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf -- dist
mkdir -p dist/solucoes
for file in index.html en.html es.html 404.html style.css app.js _headers robots.txt sitemap.xml; do
  test -f "$file"
  cp -- "$file" dist/
done
cp -- solucoes/*.html dist/solucoes/
test "$(find dist/solucoes -type f -name '*.html' | wc -l)" -eq 48
echo "Cloudflare Pages: public assets staged in dist/"
