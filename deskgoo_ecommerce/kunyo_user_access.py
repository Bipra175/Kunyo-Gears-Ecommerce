
import frappe

SITE = "erp.example.invalid"
FIELD = "custom_kunyo_account_source"
CLIENT_ADMIN = "admin@example.invalid"

AUTHORIZED_CREATORS = frozenset({
    "Administrator",
    CLIENT_ADMIN
})


def before_insert(doc, method=None):
    if frappe.local.site != SITE:
        return

    actor = frappe.session.user

    if getattr(frappe.flags, "kunyo_customer_registration", False):
        doc.set(FIELD, "Ecommerce")
        return

    if actor not in AUTHORIZED_CREATORS:
        frappe.throw(
            "You are not authorized to create ERP users.",
            frappe.PermissionError
        )

    doc.set(FIELD, "ERP")


def protect_account_source(doc, method=None):
    if frappe.local.site != SITE:
        return

    if doc.is_new():
        return

    previous = frappe.db.get_value(
        "User", doc.name, FIELD
    )

    if doc.get(FIELD) != previous:
        frappe.throw(
            "Account Source cannot be changed directly.",
            frappe.PermissionError
        )


def get_permission_query_conditions(user=None):
    if frappe.local.site != SITE:
        return ""

    user = user or frappe.session.user

    if user not in ("Administrator", CLIENT_ADMIN):
        return ""

    return "`tabUser`.`user_type` = 'System User'"


def has_permission(doc, ptype=None, user=None, debug=False):
    if frappe.local.site != SITE:
        return True

    user = user or frappe.session.user

    if user != CLIENT_ADMIN:
        return True

    if doc.is_new():
        return True

    return (
        doc.name not in ("Administrator", "Guest")
        and doc.get("user_type") == "System User"
    )
