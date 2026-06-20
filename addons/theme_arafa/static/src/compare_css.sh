#!/bin/bash
echo "=== Compare LTR vs RTL CSS ==="

# Get English (LTR) page CSS URL
ltr_css=$(curl -s http://localhost:8069/ | grep -oP '/web/assets/[^"]*frontend[^"]*\.css' | head -1)
echo "LTR CSS: $ltr_css"

# Get Arabic (RTL) page CSS URL  
rtl_css=$(curl -s -L http://localhost:8069/ar | grep -oP '/web/assets/[^"]*frontend[^"]*\.css' | head -1)
echo "RTL CSS: $rtl_css"

echo ""
echo "--- LTR CSS size ---"
curl -s "http://localhost:8069${ltr_css}" | wc -c

echo "--- RTL CSS size ---"
curl -s "http://localhost:8069${rtl_css}" | wc -c

echo ""
echo "--- Sample: LTR margin-left vs RTL margin-left ---"
echo "LTR 'margin-left' count:"
curl -s "http://localhost:8069${ltr_css}" | grep -oP 'margin-left' | wc -l
echo "RTL 'margin-left' count:"
curl -s "http://localhost:8069${rtl_css}" | grep -oP 'margin-left' | wc -l

echo ""
echo "LTR 'margin-right' count:"
curl -s "http://localhost:8069${ltr_css}" | grep -oP 'margin-right' | wc -l
echo "RTL 'margin-right' count:"
curl -s "http://localhost:8069${rtl_css}" | grep -oP 'margin-right' | wc -l

echo ""
echo "--- Check if rtlcss is installed ---"
which rtlcss 2>/dev/null || echo "rtlcss NOT found in PATH"
npm list -g rtlcss 2>/dev/null || echo "rtlcss NOT in global npm"
find / -name "rtlcss" -type f 2>/dev/null | head -3

echo ""
echo "--- First 500 chars difference ---"
diff <(curl -s "http://localhost:8069${ltr_css}" | head -c 500) <(curl -s "http://localhost:8069${rtl_css}" | head -c 500) | head -20
