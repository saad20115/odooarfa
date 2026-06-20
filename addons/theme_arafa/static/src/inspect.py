import xmlrpc.client

url = 'http://localhost:8069'
db = 'arafa_dev'
uid = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common').authenticate(db, 'admin', 'admin', {})
models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

# Check configurator landing page view (id=1856)
landing = models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'read', [[1856]], {'fields': ['arch_db', 'name', 'key']})
if landing:
    print(f"Landing view: name={landing[0]['name']}, key={landing[0]['key']}")
    arch = landing[0]['arch_db']
    print(f"Arch length: {len(arch)}")
    print(f"First 800 chars:\n{arch[:800]}")
    print("---")

# Also check all configurator snippet views
snippet_keys = [
    'website.configurator_homepage_s_cover',
    'website.configurator_homepage_s_company_team',
    'website.configurator_homepage_s_features',
    'website.configurator_homepage_s_freegrid',
    'website.configurator_homepage_s_call_to_action',
    'website.configurator_homepage_s_image_text_overlap',
]
for key in snippet_keys:
    views = models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'search_read', [[['key', '=', key]]], {'fields': ['id', 'arch_db'], 'limit': 1})
    if views:
        print(f"\n{key}: id={views[0]['id']}, arch_len={len(views[0]['arch_db'])}")
