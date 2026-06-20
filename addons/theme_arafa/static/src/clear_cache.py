import xmlrpc.client

url = 'http://localhost:8069'
db = 'arafa_dev'
uid = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common').authenticate(db, 'admin', 'admin', {})
models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

# Clear ALL asset caches
attachments = models.execute_kw(db, uid, 'admin', 'ir.attachment', 'search', [[['url', 'like', '/web/assets/']]])
if attachments:
    models.execute_kw(db, uid, 'admin', 'ir.attachment', 'unlink', [attachments])
    print(f"Cleared {len(attachments)} cached assets")
else:
    print("No cached assets found")
