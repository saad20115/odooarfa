import xmlrpc.client

url = 'http://localhost:8069'
db = 'arafa_dev'
uid = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common').authenticate(db, 'admin', 'admin', {})
models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

# Check Arabic language config
langs = models.execute_kw(db, uid, 'admin', 'res.lang', 'search_read', 
    [[['code', 'like', 'ar']]], 
    {'fields': ['id', 'name', 'code', 'direction', 'active', 'url_code']})
print("Arabic language settings:")
for l in langs:
    print(f"  id={l['id']}, name={l['name']}, code={l['code']}, direction={l['direction']}, active={l['active']}, url_code={l['url_code']}")

# Check all active languages
all_langs = models.execute_kw(db, uid, 'admin', 'res.lang', 'search_read', 
    [[['active', '=', True]]], 
    {'fields': ['id', 'name', 'code', 'direction', 'url_code']})
print("\nAll active languages:")
for l in all_langs:
    print(f"  {l['name']}: code={l['code']}, direction={l['direction']}, url_code={l['url_code']}")

# Check website language settings
website = models.execute_kw(db, uid, 'admin', 'website', 'read', [[1]], 
    {'fields': ['name', 'default_lang_id', 'language_ids']})
print(f"\nWebsite 1 config:")
print(f"  Default language: {website[0]['default_lang_id']}")
print(f"  Language IDs: {website[0]['language_ids']}")
