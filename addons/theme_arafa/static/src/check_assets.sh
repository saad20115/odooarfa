#!/bin/bash
# Check all asset URLs for 500 errors
page=$(curl -s http://localhost:8069/)
urls=$(echo "$page" | grep -oE '(href|src)="/web/assets/[^"]+"' | sed 's/.*="//;s/"//')
for url in $urls; do
    code=$(curl -s -o /dev/null -w '%{http_code}' "http://localhost:8069${url}")
    echo "$code $url"
done
