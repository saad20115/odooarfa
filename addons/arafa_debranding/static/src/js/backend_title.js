/** @odoo-module **/

import { WebClient } from "@web/webclient/webclient";
import { patch } from "@web/core/utils/patch";

// Replace "Odoo" in document title with "Arafa Construction"
patch(WebClient.prototype, {
    setup() {
        super.setup(...arguments);
        this._updateTitle();
    },
    _updateTitle() {
        const titleService = this.env.services.title;
        if (titleService) {
            const parts = titleService.getParts();
            if (parts.zopenerp) {
                titleService.setParts({ zopenerp: "Arafa Construction" });
            }
        }
    },
});

// Override document title on every change
const originalSetTitle = Object.getOwnPropertyDescriptor(Document.prototype, 'title');
if (originalSetTitle && originalSetTitle.set) {
    Object.defineProperty(document, 'title', {
        get() {
            return originalSetTitle.get.call(this);
        },
        set(value) {
            // Replace "Odoo" with "Arafa Construction"
            value = value.replace(/Odoo/gi, 'Arafa Construction');
            originalSetTitle.set.call(this, value);
        },
        configurable: true
    });
}
