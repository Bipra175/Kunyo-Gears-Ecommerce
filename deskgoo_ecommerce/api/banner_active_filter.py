import json
from urllib.parse import unquote

import frappe


BANNER_ENDPOINTS = {
    "/api/resource/Banner Image",
    "/api/resource/Banner Second",
    "/api/resource/Banner Third",
}


def apply_active_banner_filter():
    if frappe.local.site != "erp.example.invalid":
        return

    request = getattr(frappe.local, "request", None)

    if not request or request.method != "GET":
        return

    path = unquote(request.path).rstrip("/")

    if path not in BANNER_ENDPOINTS:
        return

    filters = frappe.form_dict.get("filters") or []

    if isinstance(filters, str):
        filters = json.loads(filters)

    if isinstance(filters, dict):
        filters["is_active"] = 1

    elif isinstance(filters, list):
        filters.append(["is_active", "=", 1])

    else:
        frappe.throw("Invalid banner filters")

    frappe.form_dict["filters"] = json.dumps(filters)
