import xmlrpc.client

url = 'http://localhost:8069'
db = 'arafa_dev'
uid = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common').authenticate(db, 'admin', 'admin', {})
models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

# Read the full original content from view 1856
landing = models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'read', [[1856]], {'fields': ['arch_db']})
original_arch = landing[0]['arch_db']
print(f"Original content length: {len(original_arch)} chars")

# Restore it to view 554 (website 1 homepage)
result = models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'write', [[554], {'arch_db': original_arch}])
print(f"View 554 restored: {result}")

# Clear asset caches
try:
    attachments = models.execute_kw(db, uid, 'admin', 'ir.attachment', 'search', [[['url', 'like', '/web/assets/']]])
    if attachments:
        models.execute_kw(db, uid, 'admin', 'ir.attachment', 'unlink', [attachments])
        print(f"Cleared {len(attachments)} cached assets")
except:
    pass

print("Done! Homepage restored to original configurator content.")
