import xmlrpc.client, re
url = 'http://localhost:8069'
db = 'arafa_dev'
uid = xmlrpc.client.ServerProxy(url+'/xmlrpc/2/common').authenticate(db, 'admin', 'admin', {})
models = xmlrpc.client.ServerProxy(url+'/xmlrpc/2/object')

# Check web.layout
v = models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'search_read', [[['key','=','web.layout']]], {'fields': ['id','arch_db']})
if v:
    arch = v[0]['arch_db']
    print(f"View ID: {v[0]['id']}")
    print(f"Arch length: {len(arch)}")
    # Print first 600 chars
    print(arch[:600])
    print("---")
    # Find title
    m = re.search(r'<title.*?</title>', arch, re.DOTALL)
    if m:
        print(f"Title: {m.group(0)}")
    else:
        print("No title found in arch")

# Also check website.layout title
v2 = models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'search_read', [[['key','=','website.layout']]], {'fields': ['id','arch_db']})
if v2:
    arch2 = v2[0]['arch_db']
    m2 = re.search(r'<title.*?</title>', arch2, re.DOTALL)
    if m2:
        print(f"\nWebsite title: {m2.group(0)}")
