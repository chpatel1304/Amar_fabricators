from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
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


def index(request):
    context = {
        "capabilities": Capability.objects.filter(is_featured=True)[:6],
        "machines": Machine.objects.all()[:6],
        "industries": Industry.objects.all()[:6],
        "projects": Project.objects.filter(is_featured=True)[:6],
        "clients": ClientPartner.objects.filter(is_featured=True),
        "posts": BlogPost.objects.filter(is_published=True)[:3],
        "regions": SupplyRegion.objects.all()[:6],
    }
    return render(request, "phase2/index.html", context)


def home(request):
    return redirect("index")


def about(request):
    context = {
        "clients": ClientPartner.objects.all(),
        "regions": SupplyRegion.objects.all(),
    }
    return render(request, "phase2/about.html", context)


def capabilities_list(request):
    selected_category = request.GET.get("category", "").strip()
    qs = Capability.objects.all()
    if selected_category:
        qs = qs.filter(category__iexact=selected_category)
    categories = [c[0] for c in Capability.CATEGORY_CHOICES]
    return render(
        request,
        "phase2/capabilities.html",
        {
            "capabilities": qs,
            "categories": categories,
            "selected_category": selected_category,
        },
    )


def capability_detail(request, slug):
    capability = get_object_or_404(Capability, slug=slug)
    related = Capability.objects.exclude(pk=capability.pk)[:4]
    machines = Machine.objects.filter(department__icontains=capability.category)[:4]
    return render(
        request,
        "phase2/capability_detail.html",
        {
            "capability": capability,
            "related_capabilities": related,
            "related_machines": machines,
        },
    )


def machinery(request):
    selected_dept = request.GET.get("department", "").strip()
    qs = Machine.objects.all()
    if selected_dept:
        qs = qs.filter(department__iexact=selected_dept)
    departments = [d[0] for d in Machine.DEPARTMENT_CHOICES]
    return render(
        request,
        "phase2/machinery.html",
        {
            "machines": qs,
            "departments": departments,
            "selected_department": selected_dept,
            "total_units": sum(m.quantity for m in Machine.objects.all()),
        },
    )


def projects_list(request):
    selected_industry = request.GET.get("industry", "").strip()
    qs = Project.objects.select_related("industry").all()
    if selected_industry:
        qs = qs.filter(industry__slug__iexact=selected_industry)
    industries = Industry.objects.all()
    return render(
        request,
        "phase2/projects.html",
        {
            "projects": qs,
            "industries": industries,
            "selected_industry": selected_industry,
        },
    )


def project_detail(request, slug):
    project = get_object_or_404(Project.objects.select_related("industry"), slug=slug)
    related = Project.objects.exclude(pk=project.pk)[:3]
    return render(
        request,
        "phase2/project_detail.html",
        {"project": project, "related_projects": related},
    )


def quality_compliance(request):
    return render(request, "phase2/quality.html", {"capabilities": Capability.objects.all()})


def process_view(request):
    return render(request, "phase2/process.html")


def clients_reach(request):
    return render(
        request,
        "phase2/clients.html",
        {
            "clients": ClientPartner.objects.all(),
            "domestic_regions": SupplyRegion.objects.filter(is_export=False),
            "export_regions": SupplyRegion.objects.filter(is_export=True),
        },
    )


def blog_list(request):
    selected_cat = request.GET.get("category", "").strip()
    qs = BlogPost.objects.filter(is_published=True)
    if selected_cat:
        qs = qs.filter(category__iexact=selected_cat)
    categories = [c[0] for c in BlogPost.CATEGORY_CHOICES]
    return render(
        request,
        "phase2/blog.html",
        {"posts": qs, "categories": categories, "selected_category": selected_cat},
    )


def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
    related = BlogPost.objects.filter(is_published=True).exclude(pk=post.pk)[:3]
    return render(request, "phase2/blog_detail.html", {"post": post, "related_posts": related})


def faq_view(request):
    grouped = []
    for key, label in FAQ.CATEGORY_CHOICES:
        items = list(FAQ.objects.filter(category=key, is_active=True))
        if items:
            grouped.append({"key": key, "label": label, "items": items})
    return render(request, "phase2/faq.html", {"faq_groups": grouped})


def career(request):
    jobs = JobOpening.objects.filter(is_active=True)
    if request.method == "POST":
        fullname = request.POST.get("fullname", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        role_applied = request.POST.get("role_applied", "General Application").strip()
        experience_summary = request.POST.get("experience_summary", "").strip()
        cv = request.FILES.get("cv")
        if fullname and email and phone and cv:
            Career.objects.create(
                fullname=fullname,
                email=email,
                phone=phone,
                role_applied=role_applied,
                experience_summary=experience_summary,
                cv=cv,
            )
            messages.success(request, "Your application has been submitted successfully. Our HR team will review it shortly.")
            return redirect("career")
        messages.error(request, "Please fill all required fields and upload your CV.")
    return render(request, "phase2/career.html", {"jobs": jobs})


def career_apply(request, job_id):
    job = get_object_or_404(JobOpening, pk=job_id, is_active=True)
    if request.method == "POST":
        fullname = request.POST.get("fullname", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        experience_summary = request.POST.get("experience_summary", "").strip()
        cv = request.FILES.get("cv")
        if fullname and email and phone and cv:
            Career.objects.create(
                job=job,
                fullname=fullname,
                email=email,
                phone=phone,
                role_applied=job.title,
                experience_summary=experience_summary,
                cv=cv,
            )
            messages.success(request, f"Application received for {job.title}. Thank you for applying!")
            return redirect("career_apply", job_id=job.id)
        messages.error(request, "Please complete all required fields and attach your CV.")
    return render(request, "phase2/career_apply.html", {"job": job})


def vendor_registration(request):
    if request.method == "POST":
        company_name = request.POST.get("company_name", "").strip()
        contact_person = request.POST.get("contact_person", "").strip()
        phone = request.POST.get("phone", "").strip()
        email = request.POST.get("email", "").strip()
        supply_category = request.POST.get("supply_category", "").strip()
        years_raw = request.POST.get("years_in_business", "1").strip()
        try:
            years = max(0, int(years_raw))
        except ValueError:
            years = 1
        description = request.POST.get("description", "").strip()
        if company_name and contact_person and phone and email and supply_category:
            VendorRegistration.objects.create(
                company_name=company_name,
                contact_person=contact_person,
                phone=phone,
                email=email,
                supply_category=supply_category,
                years_in_business=years,
                description=description,
                gst_certificate=request.FILES.get("gst_certificate"),
                udyam_certificate=request.FILES.get("udyam_certificate"),
                brochure=request.FILES.get("brochure"),
            )
            messages.success(request, "Vendor registration submitted! Our procurement team will evaluate your profile.")
            return redirect("vendor_registration")
        messages.error(request, "Please fill in all required vendor fields.")
    return render(request, "phase2/vendor.html")


def contact(request):
    pre_subject = request.GET.get("subject", "").strip()
    if request.method == "POST":
        fullname = request.POST.get("fullname", "").strip()
        company = request.POST.get("company", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        subject = request.POST.get("subject", "General Inquiry / RFQ").strip() or "General Inquiry / RFQ"
        batch_type = request.POST.get("batch_type", "").strip()
        nda_requested = request.POST.get("nda_requested") == "on"
        message = request.POST.get("message", "").strip()
        meta_notes = []
        if batch_type:
            meta_notes.append(f"Batch Type: {batch_type}")
        if nda_requested:
            meta_notes.append("Mutual NDA Requested: YES")
        if meta_notes:
            message = f"[{' | '.join(meta_notes)}]\n\n{message}"
        attachment = request.FILES.get("attachment")
        if fullname and email and message:
            Contact.objects.create(
                fullname=fullname,
                company=company,
                email=email,
                phone=phone,
                subject=subject,
                message=message,
                attachment=attachment,
            )
            messages.success(request, "Thank you! Your inquiry / RFQ has been logged in our system. Our engineering desk will respond within 24 business hours.")
            return redirect("contact")
        messages.error(request, "Please enter your name, email, and project details.")
    return render(request, "phase2/contact.html", {"pre_subject": pre_subject})


def newsletter_subscribe(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        if email:
            _, created = NewsletterSubscriber.objects.get_or_create(email=email)
            if created:
                messages.success(request, "Subscribed! You'll receive quarterly fabrication & machining insights.")
            else:
                messages.info(request, "You're already subscribed to Amar Fabricators updates.")
    return redirect(request.META.get("HTTP_REFERER", "index"))


def error_404_view(request, exception):
    return render(request, "phase2/404.html", status=404)


def materials_guide(request):
    selected_family = request.GET.get("family", "").strip()
    qs = MaterialGrade.objects.all()
    if selected_family:
        qs = qs.filter(family__iexact=selected_family)
    families = [f[0] for f in MaterialGrade.FAMILY_CHOICES]
    return render(
        request,
        "phase2/materials.html",
        {"materials": qs, "families": families, "selected_family": selected_family},
    )


def ndt_testing(request):
    return render(request, "phase2/ndt_testing.html")


def weight_calculator(request):
    return render(request, "phase2/weight_calculator.html")


def downloads_center(request):
    selected_cat = request.GET.get("category", "").strip()
    qs = TechnicalDownload.objects.filter(is_active=True)
    if selected_cat:
        qs = qs.filter(category__iexact=selected_cat)
    categories = [c[0] for c in TechnicalDownload.CATEGORY_CHOICES]
    return render(
        request,
        "phase2/downloads.html",
        {"downloads": qs, "categories": categories, "selected_category": selected_cat},
    )
