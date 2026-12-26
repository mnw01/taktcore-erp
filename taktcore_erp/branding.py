import frappe

BRAND = "Taktcore ERP"
BRANDED_APPS = ("erpnext", "taktcore_erp")


def extend_bootinfo(bootinfo):
    """Show ERPNext under our own name and logo. Display only: routes and permissions stay as they are."""
    # Logo comes from Website Settings > App Logo; without one the desk draws the letter T.
    logo = frappe.get_website_settings("app_logo") or None

    for app in bootinfo.get("app_data") or []:
        if app.get("app_name") in BRANDED_APPS:
            app["app_title"] = BRAND
            app["app_logo_url"] = logo
