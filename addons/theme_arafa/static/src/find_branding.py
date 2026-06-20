import xmlrpc.client

url = 'http://localhost:8069'
db = 'arafa_dev'
uid = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common').authenticate(db, 'admin', 'admin', {})
models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

# Find branding-related templates
for keyword in ['brand_promotion', 'powered', 'odoo_logo', 'copyright']:
    views = models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'search_read', 
        [[['key', 'like', keyword]]], {'fields': ['id', 'key', 'name'], 'limit': 10})
    if views:
        for v in views:
            print(f"  id={v['id']}, key={v['key']}, name={v['name']}")

# Also check for the specific footer branding
views2 = models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'search_read', 
    [[['key', 'like', 'website.footer']]], {'fields': ['id', 'key', 'name'], 'limit': 10})
print("\nFooter views:")
for v in views2:
    print(f"  id={v['id']}, key={v['key']}, name={v['name']}")

# Check the layout template
views3 = models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'search_read', 
    [[['key', '=', 'website.layout']]], {'fields': ['id', 'key', 'name'], 'limit': 5})
print("\nLayout views:")
for v in views3:
    print(f"  id={v['id']}, key={v['key']}, name={v['name']}")
