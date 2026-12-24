import csv
from functools import wraps
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib import messages
from django.http import HttpResponse
from django.db.models import Q
from .models import (
    SiteSetting,
    Capability,
    Machine,
    Industry,
    Project,
    ClientPartner,
    SupplyRegion,
    BlogPost,
    FAQ,
    JobOpening,
    Contact,
    Career,
    VendorRegistration,
    NewsletterSubscriber,
    MaterialGrade,
    TechnicalDownload,
)
from .forms import (
    SiteSettingForm,
    CapabilityForm,
    MachineForm,
    IndustryForm,
    ProjectForm,
    ClientPartnerForm,
    SupplyRegionForm,
    BlogPostForm,
    FAQForm,
    JobOpeningForm,
    MaterialGradeForm,
    TechnicalDownloadForm,
)


def cms_staff_required(view_func):
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_staff:
            return redirect("cms_login")
        return view_func(request, *args, **kwargs)
    return _wrapped


def cms_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect("cms_dashboard")
    error = None
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect("cms_dashboard")
        error = "Invalid staff credentials. Please try again."
    return render(request, "cms/login.html", {"error": error})


def cms_logout(request):
    logout(request)
    return redirect("cms_login")


@cms_staff_required
def cms_dashboard(request):
    stats = {
        "capabilities": Capability.objects.count(),
        "machines": Machine.objects.count(),
        "projects": Project.objects.count(),
        "industries": Industry.objects.count(),
        "clients": ClientPartner.objects.count(),
        "posts": BlogPost.objects.count(),
        "faqs": FAQ.objects.count(),
        "jobs": JobOpening.objects.filter(is_active=True).count(),
        "inquiries_total": Contact.objects.count(),
        "inquiries_new": Contact.objects.filter(status="New").count(),
        "applications_new": Career.objects.filter(status="New").count(),
        "vendors_pending": VendorRegistration.objects.filter(status="Pending").count(),
        "subscribers": NewsletterSubscriber.objects.count(),
    }
    inquiries_by_status = [
        {"label": label, "count": Contact.objects.filter(status=key).count()}
        for key, label in Contact.STATUS_CHOICES
    ]
    total_inq = max(1, Contact.objects.count())
    for row in inquiries_by_status:
        row["pct"] = round((row["count"] / total_inq) * 100)

    context = {
        "active_nav": "dashboard",
        "stats": stats,
        "inquiries_by_status": inquiries_by_status,
        "recent_inquiries": Contact.objects.all()[:5],
        "recent_applications": Career.objects.all()[:5],
        "recent_vendors": VendorRegistration.objects.all()[:5],
    }
    return render(request, "cms/dashboard.html", context)


@cms_staff_required
def cms_settings(request):
    obj = SiteSetting.get_solo()
    if request.method == "POST":
        form = SiteSettingForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, "Site settings and KPI counters updated.")
            return redirect("cms_settings")
    else:
        form = SiteSettingForm(instance=obj)
    return render(request, "cms/settings.html", {"active_nav": "settings", "form": form})


# ---- Generic CRUD Config ----
CRUD_CONFIG = {
    "capabilities": {
        "model": Capability,
        "form": CapabilityForm,
        "title": "Capabilities & Services",
        "singular": "Capability",
        "search_fields": ["title", "category", "spec_badge", "materials"],
        "columns": [("title", "Title"), ("category", "Category"), ("spec_badge", "Spec Badge"), ("is_featured", "Featured"), ("sort_order", "Order")],
    },
    "machines": {
        "model": Machine,
        "form": MachineForm,
        "title": "Machinery & Equipment",
        "singular": "Machine",
        "search_fields": ["name", "department", "capacity_spec", "status"],
        "columns": [("name", "Machine"), ("department", "Department"), ("capacity_spec", "Capacity"), ("quantity", "Qty"), ("status", "Status")],
    },
    "industries": {
        "model": Industry,
        "form": IndustryForm,
        "title": "Industries Served",
        "singular": "Industry",
        "search_fields": ["name", "tagline"],
        "columns": [("name", "Industry"), ("slug", "Slug"), ("tagline", "Tagline"), ("sort_order", "Order")],
    },
    "projects": {
        "model": Project,
        "form": ProjectForm,
        "title": "Projects & Portfolio",
        "singular": "Project",
        "search_fields": ["title", "location", "material", "client_sector"],
        "columns": [("title", "Project Title"), ("industry", "Industry"), ("location", "Location"), ("year", "Year"), ("is_featured", "Featured")],
    },
    "clients": {
        "model": ClientPartner,
        "form": ClientPartnerForm,
        "title": "Clients & OEM Partners",
        "singular": "Client",
        "search_fields": ["name", "sector"],
        "columns": [("name", "Company Name"), ("sector", "Sector"), ("is_featured", "Featured"), ("sort_order", "Order")],
    },
    "regions": {
        "model": SupplyRegion,
        "form": SupplyRegionForm,
        "title": "Supply & Export Regions",
        "singular": "Region",
        "search_fields": ["location_name", "state_or_country"],
        "columns": [("location_name", "City / Hub"), ("state_or_country", "State / Country"), ("deliveries_count", "Deliveries"), ("is_export", "Export"), ("is_hq", "HQ")],
    },
    "blog": {
        "model": BlogPost,
        "form": BlogPostForm,
        "title": "Engineering Insights (Blog)",
        "singular": "Article",
        "search_fields": ["title", "category", "excerpt"],
        "columns": [("title", "Title"), ("category", "Category"), ("read_time", "Read Time"), ("is_published", "Published"), ("published_at", "Date")],
    },
    "faqs": {
        "model": FAQ,
        "form": FAQForm,
        "title": "FAQs",
        "singular": "FAQ",
        "search_fields": ["question", "category", "answer"],
        "columns": [("question", "Question"), ("category", "Category"), ("is_active", "Active"), ("sort_order", "Order")],
    },
    "jobs": {
        "model": JobOpening,
        "form": JobOpeningForm,
        "title": "Job Openings",
        "singular": "Job Opening",
        "search_fields": ["title", "department", "location"],
        "columns": [("title", "Role"), ("department", "Department"), ("job_type", "Type"), ("experience", "Exp"), ("is_active", "Active")],
    },
    "materials": {
        "model": MaterialGrade,
        "form": MaterialGradeForm,
        "title": "Materials & Finishes Guide",
        "singular": "Material Grade",
        "search_fields": ["name", "family", "standards"],
        "columns": [("name", "Grade / Finish"), ("family", "Family"), ("standards", "Standards"), ("density_g_cm3", "Density"), ("sort_order", "Order")],
    },
    "downloads": {
        "model": TechnicalDownload,
        "form": TechnicalDownloadForm,
        "title": "Technical Downloads",
        "singular": "Document",
        "search_fields": ["title", "category", "file_code"],
        "columns": [("title", "Document Title"), ("category", "Category"), ("file_code", "Code"), ("file_format", "Format"), ("is_active", "Active")],
    },
}


@cms_staff_required
def cms_list(request, section):
    cfg = CRUD_CONFIG.get(section)
    if not cfg:
        return redirect("cms_dashboard")
    model = cfg["model"]
    qs = model.objects.all()
    q = request.GET.get("q", "").strip()
    if q:
        query = Q()
        for field in cfg["search_fields"]:
            query |= Q(**{f"{field}__icontains": q})
        qs = qs.filter(query)

    rows = []
    for obj in qs:
        cells = []
        for field_name, _ in cfg["columns"]:
            val = getattr(obj, field_name)
            if isinstance(val, bool):
                val = "Yes" if val else "No"
            elif val is None or val == "":
                val = "—"
            cells.append(val)
        rows.append({"id": obj.pk, "cells": cells})

    return render(
        request,
        "cms/list.html",
        {
            "active_nav": section,
            "section": section,
            "title": cfg["title"],
            "singular": cfg["singular"],
            "headers": [label for _, label in cfg["columns"]],
            "rows": rows,
            "q": q,
            "total": qs.count(),
        },
    )


@cms_staff_required
def cms_create(request, section):
    cfg = CRUD_CONFIG.get(section)
    if not cfg:
        return redirect("cms_dashboard")
    form_class = cfg["form"]
    if request.method == "POST":
        form = form_class(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, f"{cfg['singular']} created successfully.")
            return redirect("cms_list", section=section)
    else:
        form = form_class()
    return render(
        request,
        "cms/form.html",
        {
            "active_nav": section,
            "section": section,
            "title": f"Add {cfg['singular']}",
            "list_title": cfg["title"],
            "form": form,
            "is_edit": False,
        },
    )


@cms_staff_required
def cms_edit(request, section, pk):
    cfg = CRUD_CONFIG.get(section)
    if not cfg:
        return redirect("cms_dashboard")
    obj = get_object_or_404(cfg["model"], pk=pk)
    form_class = cfg["form"]
    if request.method == "POST":
        form = form_class(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, f"{cfg['singular']} updated successfully.")
            return redirect("cms_list", section=section)
    else:
        form = form_class(instance=obj)
    return render(
        request,
        "cms/form.html",
        {
            "active_nav": section,
            "section": section,
            "title": f"Edit {cfg['singular']}",
            "list_title": cfg["title"],
            "form": form,
            "is_edit": True,
            "object": obj,
        },
    )


@cms_staff_required
def cms_delete(request, section, pk):
    cfg = CRUD_CONFIG.get(section)
    if not cfg:
        return redirect("cms_dashboard")
    obj = get_object_or_404(cfg["model"], pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, f"{cfg['singular']} deleted.")
    return redirect("cms_list", section=section)


# ---- Inbox Modules ----
@cms_staff_required
def cms_inquiries(request):
    status_filter = request.GET.get("status", "").strip()
    qs = Contact.objects.all()
    if status_filter:
        qs = qs.filter(status=status_filter)
    return render(
        request,
        "cms/inquiries.html",
        {
            "active_nav": "inquiries",
            "items": qs,
            "status_filter": status_filter,
            "choices": [c[0] for c in Contact.STATUS_CHOICES],
        },
    )


@cms_staff_required
def cms_inquiry_status(request, pk):
    obj = get_object_or_404(Contact, pk=pk)
    if request.method == "POST":
        new_status = request.POST.get("status")
        if new_status in dict(Contact.STATUS_CHOICES):
            obj.status = new_status
            obj.save()
            messages.success(request, f"Inquiry status updated to {new_status}.")
    return redirect("cms_inquiries")


@cms_staff_required
def cms_inquiry_delete(request, pk):
    obj = get_object_or_404(Contact, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Inquiry deleted.")
    return redirect("cms_inquiries")


@cms_staff_required
def cms_applications(request):
    qs = Career.objects.select_related("job").all()
    return render(
        request,
        "cms/applications.html",
        {
            "active_nav": "applications",
            "items": qs,
            "choices": [c[0] for c in Career.STATUS_CHOICES],
        },
    )


@cms_staff_required
def cms_application_status(request, pk):
    obj = get_object_or_404(Career, pk=pk)
    if request.method == "POST":
        new_status = request.POST.get("status")
        if new_status in dict(Career.STATUS_CHOICES):
            obj.status = new_status
            obj.save()
            messages.success(request, f"Application marked as {new_status}.")
    return redirect("cms_applications")


@cms_staff_required
def cms_vendors(request):
    qs = VendorRegistration.objects.all()
    return render(
        request,
        "cms/vendors.html",
        {
            "active_nav": "vendors",
            "items": qs,
            "choices": [c[0] for c in VendorRegistration.STATUS_CHOICES],
        },
    )


@cms_staff_required
def cms_vendor_status(request, pk):
    obj = get_object_or_404(VendorRegistration, pk=pk)
    if request.method == "POST":
        new_status = request.POST.get("status")
        if new_status in dict(VendorRegistration.STATUS_CHOICES):
            obj.status = new_status
            obj.save()
            messages.success(request, f"Vendor status updated to {new_status}.")
    return redirect("cms_vendors")


@cms_staff_required
def cms_subscribers(request):
    qs = NewsletterSubscriber.objects.all()
    return render(request, "cms/subscribers.html", {"active_nav": "subscribers", "items": qs})


@cms_staff_required
def cms_inquiries_export(request):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="amar_rfq_inquiries.csv"'
    writer = csv.writer(response)
    writer.writerow(["Name", "Company", "Email", "Phone", "Subject", "Status", "Message", "Created At"])
    for item in Contact.objects.all():
        writer.writerow([
            item.fullname,
            item.company,
            item.email,
            item.phone,
            item.subject,
            item.status,
            item.message,
            item.created_at.strftime("%Y-%m-%d %H:%M") if item.created_at else "",
        ])
    return response


@cms_staff_required
def cms_account(request):
    pw_form = PasswordChangeForm(user=request.user)
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "profile":
            username = request.POST.get("username", "").strip()
            email = request.POST.get("email", "").strip()
            if username:
                request.user.username = username
                request.user.email = email
                request.user.save()
                messages.success(request, "Account profile updated.")
                return redirect("cms_account")
        elif action == "password":
            pw_form = PasswordChangeForm(user=request.user, data=request.POST)
            if pw_form.is_valid():
                user = pw_form.save()
                update_session_auth_hash(request, user)
                messages.success(request, "Password changed successfully.")
                return redirect("cms_account")
    for field in pw_form.fields.values():
        field.widget.attrs.setdefault("class", "cms-input")
    return render(request, "cms/account.html", {"active_nav": "account", "pw_form": pw_form})


@cms_staff_required
def cms_subscribers_export(request):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="amar_newsletter_subscribers.csv"'
    writer = csv.writer(response)
    writer.writerow(["Email", "Subscribed At"])
    for sub in NewsletterSubscriber.objects.all():
        writer.writerow([sub.email, sub.subscribed_at.strftime("%Y-%m-%d %H:%M")])
    return response
