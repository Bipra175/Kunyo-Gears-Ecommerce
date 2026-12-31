import frappe


@frappe.whitelist(allow_guest=True, methods=["GET"])
def get_banner_strip():
    """Return banner images with their individual links."""

    doc = frappe.get_single("Banner Section")

    link_fields = {
        1: "banner_link__1",
        2: "banner_link__2",
        3: "banner_link__3",
        4: "banner_link_4",
        5: "banner_link__5",
        6: "banner_link_6"
    }

    right_banners = []

    for position in range(1, 7):
        image = doc.get(f"banner_image_{position}")

        if image:
            right_banners.append({
                "position": position,
                "image": image,
                "link": doc.get(link_fields[position]) or None
            })

    return {
        "left_banner_strip": {
            "image": doc.get("left_banner_strip_image") or None,
            "link": doc.get("left_banner_link") or None
        },
        "right_banner_strip": right_banners
    }
