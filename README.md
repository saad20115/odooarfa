# Arafa Construction - Odoo 19 Custom Modules
# عرفة للإنشاءات والأنظمة المتخصصة

Custom Odoo 19 modules for Arafa Construction and Specialized Systems.

## Modules

### arafa_debranding
Removes all Odoo branding from website and backend:
- "Powered by Odoo" footer
- Odoo meta tags
- Backend window title
- Login page branding

## Deployment

### On VPS (alongside existing Odoo 18):

```bash
# 1. Clone
cd /opt
git clone https://github.com/saad20115/odooarfa.git

# 2. Add to Odoo 19 config
# addons_path = ...,/opt/odooarfa/addons

# 3. Restart Odoo 19
sudo systemctl restart odoo19

# 4. Future updates
cd /opt/odooarfa && git pull && sudo systemctl restart odoo19
```

## Tech Stack
- Odoo 19 Community
- Python 3.12+
- PostgreSQL 16

## Author
Arafa Development Team
