import xmlrpc.client
url = 'http://localhost:8069'
db = 'arafa_dev'
uid = xmlrpc.client.ServerProxy(url+'/xmlrpc/2/common').authenticate(db, 'admin', 'admin', {})
models = xmlrpc.client.ServerProxy(url+'/xmlrpc/2/object')

# Find header-related views
for kw in ['website.header', 'website.option_header', 'website.navbar']:
    views = models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'search_read', 
        [[['key', 'like', kw], ['active', '=', True]]], 
        {'fields': ['id', 'key', 'name'], 'limit': 15})
    for v in views:
        print(f"  {v['id']}: {v['key']} - {v['name']}")

# Get the actual header template
print("\n=== Header template content ===")
hv = models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'search_read', 
    [[['key', '=', 'website.header_default']]], {'fields': ['id', 'arch_db']})
if hv:
    print(hv[0]['arch_db'][:800])
else:
    # Try other header keys
    for key in ['website.header', 'website.template_header_default']:
        hv2 = models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'search_read', 
            [[['key', '=', key]]], {'fields': ['id', 'arch_db']})
        if hv2:
            print(f"Found: {key}")
            print(hv2[0]['arch_db'][:800])
            break
