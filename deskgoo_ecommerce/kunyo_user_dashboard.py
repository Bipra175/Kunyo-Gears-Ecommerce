import frappe

SITE = "erp.example.invalid"

ALLOWED_USERS = frozenset({
    "Administrator",
    "admin@example.invalid"
})


def check_access():
    if (
        frappe.local.site != SITE
        or frappe.session.user not in ALLOWED_USERS
    ):
        frappe.throw(
            "Not permitted",
            frappe.PermissionError
        )


@frappe.whitelist()
def system_users():
    check_access()

    total = frappe.db.count(
        "User",
        {
            "custom_kunyo_account_source": "ERP",
            "enabled": 1
        }
    )

    return {
        "value": int(total),
        "fieldtype": "Int"
    }


@frappe.whitelist()
def website_users():
    check_access()

    total = frappe.db.sql("""
        SELECT COUNT(DISTINCT u.name)
        FROM `tabUser` u
        WHERE u.enabled = 1
          AND u.custom_kunyo_account_source != 'ERP'
          AND u.name NOT IN (
              'Guest',
              'Administrator',
              'demo-user1@example.invalid',
              'demo-user2@example.invalid'
          )
          AND (
              u.user_type = 'Website User'
              OR u.custom_kunyo_account_source = 'Ecommerce'
              OR EXISTS (
                  SELECT 1
                  FROM `tabPortal User` p
                  WHERE p.user = u.name
                    AND p.parenttype = 'Customer'
              )
          )
    """)[0][0]

    return {
        "value": int(total),
        "fieldtype": "Int"
    }


@frappe.whitelist()
def failed_login_attempts():
    check_access()

    total = frappe.db.sql("""
        SELECT COUNT(*)
        FROM `tabActivity Log`
        WHERE status = 'Failed'
          AND operation = 'Login'
          AND creation >= DATE_SUB(
              NOW(), INTERVAL 7 DAY
          )
    """)[0][0]

    return {
        "value": int(total),
        "fieldtype": "Int"
    }
