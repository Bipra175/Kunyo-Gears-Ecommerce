
import frappe
from frappe.core.doctype.user.user import sign_up as original_sign_up


@frappe.whitelist(allow_guest=True)
def sign_up(email: str, full_name: str, redirect_to: str):
    if frappe.local.site != "erp.example.invalid":
        return original_sign_up(email, full_name, redirect_to)

    previous = frappe.flags.get("kunyo_customer_registration")

    try:
        frappe.flags.kunyo_customer_registration = True

        return original_sign_up(
            email, full_name, redirect_to
        )

    finally:
        frappe.flags.kunyo_customer_registration = previous
