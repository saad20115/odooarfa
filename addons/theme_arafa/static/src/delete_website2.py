import xmlrpc.client

url = 'http://localhost:8069'
db = 'arafa_dev'
uid = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common').authenticate(db, 'admin', 'admin', {})
models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

# List all websites
websites = models.execute_kw(db, uid, 'admin', 'website', 'search_read', [[]], {'fields': ['id', 'name', 'domain']})
for w in websites:
    print(f"Website: id={w['id']}, name={w['name']}, domain={w['domain']}")

# Delete website 2 (My Website 2)
if len(websites) > 1:
    ws2 = [w for w in websites if w['id'] != 1]
    for w in ws2:
        print(f"\nDeleting website: id={w['id']}, name={w['name']}...")
        
        # Delete pages linked to this website
        pages = models.execute_kw(db, uid, 'admin', 'website.page', 'search', [[['website_id', '=', w['id']]]])
        if pages:
            models.execute_kw(db, uid, 'admin', 'website.page', 'unlink', [pages])
            print(f"  Deleted {len(pages)} pages")
        
        # Delete views linked to this website
        views = models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'search', [[['website_id', '=', w['id']]]])
        if views:
            models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'write', [views, {'active': False}])
            models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'unlink', [views])
            print(f"  Deleted {len(views)} views")
        
        # Delete the website itself
        result = models.execute_kw(db, uid, 'admin', 'website', 'unlink', [[w['id']]])
        print(f"  Website deleted: {result}")

# Verify
remaining = models.execute_kw(db, uid, 'admin', 'website', 'search_read', [[]], {'fields': ['id', 'name']})
print(f"\nRemaining websites: {remaining}")
