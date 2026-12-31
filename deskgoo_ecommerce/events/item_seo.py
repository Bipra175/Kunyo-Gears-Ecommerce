import frappe


FRONTEND_ORIGIN = "https://kunyo.com.np"


def get_item_slug(item_name):
    return (
        frappe.db.get_value(
            "Item",
            item_name,
            "custom_item_slug"
        )
        or ""
    ).strip()


def sync_item_seo_after_rename(doc, method=None, old=None, new=None, merge=None):
    if not old or not new or old == new:
        return

    seo_name = frappe.db.get_value(
        "SEO Settings",
        {
            "document_type": "Item",
            "document_name": old,
            "is_active": 1
        },
        "name"
    )

    if not seo_name:
        return

    # Item Code may change, but frontend URL must use Item Slug
    item_slug = get_item_slug(new)

    seo = frappe.get_doc("SEO Settings", seo_name)

    # Keep SEO linked to the renamed Item
    seo.document_name = new

    if item_slug:
        seo.seo_url = item_slug

    seo.save(ignore_permissions=True)


def sync_item_seo_after_save(doc, method=None):
    if doc.flags.in_insert:
        return

    seo_name = frappe.db.get_value(
        "SEO Settings",
        {
            "document_type": "Item",
            "document_name": doc.name,
            "is_active": 1
        },
        "name"
    )

    if not seo_name:
        return

    item_slug = (doc.custom_item_slug or "").strip()

    title = f"{doc.item_name} - Buy Online in Nepal"
    desc = (
        f"Shop {doc.item_name} from {doc.item_group} category. "
        "Best price and fast delivery across Nepal."
    )

    seo = frappe.get_doc("SEO Settings", seo_name)

    # Keep SEO URL synchronized with dedicated Item Slug
    if item_slug:
        seo.seo_url = item_slug

    seo.meta_title = title[:60]
    seo.meta_description = desc[:155]
    seo.keywords = f"{doc.item_name}, {doc.item_group}, {doc.brand or ''}"

    seo.og_title = title[:60]
    seo.og_description = desc[:155]

    seo.twitter_title = title[:60]
    seo.twitter_description = desc[:155]

    seo.save(ignore_permissions=True)
