#!/bin/bash
echo "=== Verify RTL CSS after rtlcss install ==="

# Trigger Arabic page to generate new RTL CSS
curl -s -L http://localhost:8069/ar > /dev/null

# Get new CSS URLs
ltr_css=$(curl -s http://localhost:8069/ | grep -oP '/web/assets/[^"]*frontend[^"]*\.css' | head -1)
rtl_css=$(curl -s -L http://localhost:8069/ar | grep -oP '/web/assets/[^"]*frontend[^"]*\.css' | head -1)

echo "LTR: $ltr_css"
echo "RTL: $rtl_css"

echo ""
echo "--- File sizes ---"
ltr_size=$(curl -s "http://localhost:8069${ltr_css}" | wc -c)
rtl_size=$(curl -s "http://localhost:8069${rtl_css}" | wc -c)
echo "LTR: $ltr_size bytes"
echo "RTL: $rtl_size bytes"

echo ""
echo "--- margin-left counts ---"
ltr_ml=$(curl -s "http://localhost:8069${ltr_css}" | grep -oP 'margin-left' | wc -l)
rtl_ml=$(curl -s "http://localhost:8069${rtl_css}" | grep -oP 'margin-left' | wc -l)
echo "LTR margin-left: $ltr_ml"
echo "RTL margin-left: $rtl_ml"

echo ""
echo "--- margin-right counts ---"
ltr_mr=$(curl -s "http://localhost:8069${ltr_css}" | grep -oP 'margin-right' | wc -l)
rtl_mr=$(curl -s "http://localhost:8069${rtl_css}" | grep -oP 'margin-right' | wc -l)
echo "LTR margin-right: $ltr_mr"
echo "RTL margin-right: $rtl_mr"

echo ""
if [ "$ltr_ml" != "$rtl_ml" ]; then
    echo "✅ RTL CSS is DIFFERENT from LTR - rtlcss is working!"
else
    echo "❌ RTL CSS is SAME as LTR - rtlcss NOT working!"
fi
