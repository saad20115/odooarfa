import xmlrpc.client
url = 'http://localhost:8069'
db = 'arafa_dev'
uid = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common').authenticate(db, 'admin', 'admin', {})
models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')
for vid in [186, 187, 560]:
    v = models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'read', [[vid]], {'fields': ['key', 'arch_db']})
    key = v[0]['key']
    arch = v[0]['arch_db']
    print(f"=== View {vid}: {key} ===")
    print(arch[:800])
    print()
