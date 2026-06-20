import xmlrpc.client

url = 'http://localhost:8069'
db = 'arafa_dev'
uid = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common').authenticate(db, 'admin', 'admin', {})
models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

# Find menu items that need translation
menus = models.execute_kw(db, uid, 'admin', 'website.menu', 'search_read', 
    [[['website_id', '=', 1]]], 
    {'fields': ['id', 'name', 'url', 'parent_id', 'sequence']})

print("Current menu items:")
for m in menus:
    parent = m['parent_id'][1] if m['parent_id'] else 'Root'
    print(f"  id={m['id']}, name='{m['name']}', url={m['url']}, parent={parent}")

# Translation mapping for menu items
translations = {
    'Services': 'خدماتنا',
    'News': 'الأخبار', 
    'About Us': 'من نحن',
    'Homepage': 'الرئيسية',
    'Get Started': 'ابدأ الآن',
}

# Apply translations to menus via ir.translation / directly
for menu in menus:
    if menu['name'] in translations:
        ar_name = translations[menu['name']]
        print(f"\nTranslating menu '{menu['name']}' -> '{ar_name}'...")
        
        # In Odoo 18/19, translations are stored in ir.translation or directly in the model
        # Let's try to update the translation via update_field_translations
        try:
            models.execute_kw(db, uid, 'admin', 'website.menu', 'update_field_translations', 
                [[menu['id']], {'name': {'ar_001': ar_name}}])
            print(f"  Done via update_field_translations")
        except Exception as e:
            print(f"  Error with update_field_translations: {e}")
            # Try alternative method
            try:
                models.execute_kw(db, uid, 'admin', 'website.menu', 'update_field_translations', 
                    [[menu['id']], 'name', {'ar_001': ar_name}])
                print(f"  Done via alternative method")
            except Exception as e2:
                print(f"  Error with alternative: {e2}")

print("\n=== Verifying translations ===")
# Read with context lang=ar_001
menus_ar = models.execute_kw(db, uid, 'admin', 'website.menu', 'search_read', 
    [[['website_id', '=', 1]]], 
    {'fields': ['id', 'name'], 'context': {'lang': 'ar_001'}})
for m in menus_ar:
    print(f"  id={m['id']}, name='{m['name']}'")
