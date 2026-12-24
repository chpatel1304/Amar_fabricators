from .models import SiteSetting, Capability, Contact, Career, VendorRegistration


def site_context(request):
    try:
        settings_obj = SiteSetting.get_solo()
        nav_capabilities = Capability.objects.all()[:8]
        unread_inquiries = Contact.objects.filter(status="New").count()
        unread_applications = Career.objects.filter(status="New").count()
        unread_vendors = VendorRegistration.objects.filter(status="Pending").count()
    except Exception:
        settings_obj = None
        nav_capabilities = []
        unread_inquiries = 0
        unread_applications = 0
        unread_vendors = 0

    return {
        "site": settings_obj,
        "nav_capabilities": nav_capabilities,
        "cms_badges": {
            "inquiries": unread_inquiries,
            "applications": unread_applications,
            "vendors": unread_vendors,
        },
    }
