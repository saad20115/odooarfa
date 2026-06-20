#!/bin/bash
echo "=== ARFA Website Performance Check ==="
echo ""

# 1. Homepage load time
echo "--- Homepage (/) ---"
curl -s -o /dev/null -w "HTTP %{http_code} | Time: %{time_total}s | Size: %{size_download} bytes | TTFB: %{time_starttransfer}s\n" http://localhost:8069/

# 2. Arabic page load time
echo "--- Arabic (/ar) ---"
curl -s -L -o /dev/null -w "HTTP %{http_code} | Time: %{time_total}s | Size: %{size_download} bytes | TTFB: %{time_starttransfer}s\n" http://localhost:8069/ar

# 3. CSS asset
echo "--- CSS Asset ---"
css_url=$(curl -s http://localhost:8069/ | grep -oP '/web/assets/[^"]*frontend[^"]*\.css' | head -1)
curl -s -o /dev/null -w "HTTP %{http_code} | Time: %{time_total}s | Size: %{size_download} bytes\n" "http://localhost:8069${css_url}"

# 4. JS assets
echo "--- JS Assets ---"
for js_url in $(curl -s http://localhost:8069/ | grep -oP '/web/assets/[^"]*\.js' | head -3); do
    curl -s -o /dev/null -w "HTTP %{http_code} | Time: %{time_total}s | Size: %{size_download} bytes | $js_url\n" "http://localhost:8069${js_url}"
done

# 5. Images
echo "--- Key Images ---"
for img in "website.s_kickoff_default_image" "website.s_company_team_image_1"; do
    curl -s -o /dev/null -w "HTTP %{http_code} | Time: %{time_total}s | Size: %{size_download} bytes | $img\n" "http://localhost:8069/web/image/${img}"
done

# 6. Odoo workers config
echo ""
echo "--- Odoo Config ---"
grep -E "workers|limit_memory|limit_time|proxy_mode" /etc/odoo/odoo.conf 2>/dev/null || echo "Default config (no custom settings)"

echo ""
echo "--- Database size ---"
psql -h db-dev -U odoo -d arafa_dev -t -c "SELECT pg_size_pretty(pg_database_size('arafa_dev'));" 2>/dev/null || echo "Cannot check DB size"
