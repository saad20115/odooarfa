#!/bin/bash
# Check CSS files loaded in Arabic page
echo "=== CSS files in Arabic page ==="
curl -s -L http://localhost:8069/ar | grep -oP 'href="[^"]*\.css[^"]*"'

echo ""
echo "=== Check if RTL CSS has actual flipped rules ==="
# Get the RTL CSS URL
rtl_url=$(curl -s -L http://localhost:8069/ar | grep -oP '/web/assets/[^"]*rtl[^"]*\.css' | head -1)
if [ -n "$rtl_url" ]; then
    echo "RTL CSS URL: $rtl_url"
    # Check if it contains RTL-specific rules (right/left flips)
    rtl_content=$(curl -s "http://localhost:8069${rtl_url}")
    rtl_size=${#rtl_content}
    echo "RTL CSS size: $rtl_size bytes"
    
    # Check for flipped properties
    echo "Contains 'margin-right': $(echo "$rtl_content" | grep -c 'margin-right')"
    echo "Contains 'padding-right': $(echo "$rtl_content" | grep -c 'padding-right')"
    echo "Contains 'text-align:right': $(echo "$rtl_content" | grep -c 'text-align:right')"
    echo "Contains 'float:right': $(echo "$rtl_content" | grep -c 'float:right')"
    echo "Contains 'direction:rtl': $(echo "$rtl_content" | grep -c 'direction:rtl')"
else
    echo "NO RTL CSS found!"
    
    # Check non-RTL CSS
    ltr_url=$(curl -s -L http://localhost:8069/ar | grep -oP '/web/assets/[^"]*frontend[^"]*\.css' | head -1)
    echo "Found CSS URL: $ltr_url"
fi

echo ""
echo "=== Verify URL when accessing /ar ==="
curl -s -I -L http://localhost:8069/ar 2>&1 | grep -i "location\|HTTP"
