/** @odoo-module **/

// Frontend: Remove any remaining Odoo references in the DOM
document.addEventListener('DOMContentLoaded', () => {
    // Replace "Odoo" in page title
    if (document.title.includes('Odoo')) {
        document.title = document.title.replace(/Odoo/gi, 'Arafa Construction');
    }

    // Remove any remaining Odoo branding links in footer
    document.querySelectorAll('a[href*="odoo.com"]').forEach(el => {
        const parent = el.closest('.o_brand_promotion, .o_footer_copyright');
        if (parent) {
            parent.style.display = 'none';
        } else {
            el.style.display = 'none';
        }
    });

    // Remove Odoo logo images in footer
    document.querySelectorAll('img[src*="odoo_logo"]').forEach(el => {
        const parent = el.closest('a') || el.parentElement;
        if (parent) {
            parent.style.display = 'none';
        }
    });
});
