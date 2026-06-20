import subprocess

# Get full Arabic page and check for any direction overrides
result = subprocess.run(['bash', '-c', 
    'curl -s -L http://localhost:8069/ar | grep -i "direction\\|dir=\\| ltr\\|text-align" | head -20'], 
    capture_output=True, text=True)
print("Direction-related CSS/attributes in Arabic page:")
print(result.stdout)

# Check for inline direction styles on sections
result2 = subprocess.run(['bash', '-c', 
    'curl -s -L http://localhost:8069/ar | grep -oP "style=\"[^\"]*direction[^\"]*\"" | head -10'], 
    capture_output=True, text=True)
print("\nInline direction styles:")
print(result2.stdout if result2.stdout else "  None found")

# Check if body or wrapwrap have direction overrides
result3 = subprocess.run(['bash', '-c', 
    'curl -s -L http://localhost:8069/ar | grep -oP "<body[^>]*>" | head -1'], 
    capture_output=True, text=True)
print(f"\nBody tag: {result3.stdout}")

result4 = subprocess.run(['bash', '-c', 
    'curl -s -L http://localhost:8069/ar | grep -oP "id=\"wrapwrap\"[^>]*" | head -1'], 
    capture_output=True, text=True)
print(f"Wrapwrap: {result4.stdout}")

# Check the navbar specifically
result5 = subprocess.run(['bash', '-c', 
    'curl -s -L http://localhost:8069/ar | grep -oP "<nav[^>]*>" | head -3'], 
    capture_output=True, text=True)
print(f"\nNav tags:\n{result5.stdout}")

# Get the full CSS link tags to verify RTL CSS loads
result6 = subprocess.run(['bash', '-c', 
    'curl -s -L http://localhost:8069/ar | grep -oP "href=\"[^\"]*\\.css[^\"]*\"" | head -5'], 
    capture_output=True, text=True)
print(f"CSS files loaded:\n{result6.stdout}")
