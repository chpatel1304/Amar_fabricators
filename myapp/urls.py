from django.urls import path
from . import views, cms_views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    # ---- Public Website ----
    path("", views.index, name="index"),
    path("home/", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("about-us/", views.about, name="about-us"),
    path("capabilities/", views.capabilities_list, name="capabilities"),
    path("capabilities/<slug:slug>/", views.capability_detail, name="capability_detail"),
    path("manu-cap/", views.capabilities_list, name="manu-cap"),
    path("machinery/", views.machinery, name="machinery"),
    path("projects/", views.projects_list, name="projects"),
    path("projects/<slug:slug>/", views.project_detail, name="project_detail"),
    path("quality/", views.quality_compliance, name="quality"),
    path("ndt-testing/", views.ndt_testing, name="ndt_testing"),
    path("materials/", views.materials_guide, name="materials"),
    path("tools/weight-calculator/", views.weight_calculator, name="weight_calculator"),
    path("downloads/", views.downloads_center, name="downloads"),
    path("process/", views.process_view, name="process"),
    path("clients/", views.clients_reach, name="clients"),
    path("blog/", views.blog_list, name="blog"),
    path("blog/<slug:slug>/", views.blog_detail, name="blog_detail"),
    path("faq/", views.faq_view, name="faq"),
    path("career/", views.career, name="career"),
    path("career/apply/<int:job_id>/", views.career_apply, name="career_apply"),
    path("vendor-registration/", views.vendor_registration, name="vendor_registration"),
    path("contact/", views.contact, name="contact"),
    path("newsletter/subscribe/", views.newsletter_subscribe, name="newsletter_subscribe"),

    # ---- Custom CMS Portal ----
    path("cms/login/", cms_views.cms_login, name="cms_login"),
    path("cms/logout/", cms_views.cms_logout, name="cms_logout"),
    path("cms/", cms_views.cms_dashboard, name="cms_dashboard"),
    path("cms/settings/", cms_views.cms_settings, name="cms_settings"),
    path("cms/account/", cms_views.cms_account, name="cms_account"),
    path("cms/inquiries/", cms_views.cms_inquiries, name="cms_inquiries"),
    path("cms/inquiries/export/", cms_views.cms_inquiries_export, name="cms_inquiries_export"),
    path("cms/inquiries/<int:pk>/status/", cms_views.cms_inquiry_status, name="cms_inquiry_status"),
    path("cms/inquiries/<int:pk>/delete/", cms_views.cms_inquiry_delete, name="cms_inquiry_delete"),
    path("cms/applications/", cms_views.cms_applications, name="cms_applications"),
    path("cms/applications/<int:pk>/status/", cms_views.cms_application_status, name="cms_application_status"),
    path("cms/vendors/", cms_views.cms_vendors, name="cms_vendors"),
    path("cms/vendors/<int:pk>/status/", cms_views.cms_vendor_status, name="cms_vendor_status"),
    path("cms/subscribers/", cms_views.cms_subscribers, name="cms_subscribers"),
    path("cms/subscribers/export/", cms_views.cms_subscribers_export, name="cms_subscribers_export"),
    path("cms/<str:section>/", cms_views.cms_list, name="cms_list"),
    path("cms/<str:section>/add/", cms_views.cms_create, name="cms_create"),
    path("cms/<str:section>/<int:pk>/edit/", cms_views.cms_edit, name="cms_edit"),
    path("cms/<str:section>/<int:pk>/delete/", cms_views.cms_delete, name="cms_delete"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
