from django.db import models
from django.utils.text import slugify


class SiteSetting(models.Model):
    company_name = models.CharField(max_length=150, default="Amar Fabricators & Engineers")
    short_name = models.CharField(max_length=80, default="AMAR FABRICATORS")
    tagline = models.CharField(max_length=255, default="Precision Metal Fabrication & Heavy CNC Machining Since 1984")
    established_year = models.CharField(max_length=10, default="1984")
    iso_certification = models.CharField(max_length=100, default="ISO 9001:2015")
    phone = models.CharField(max_length=40, default="+91 XX XXXX XXXX")
    whatsapp = models.CharField(max_length=40, blank=True, default="")
    email = models.EmailField(default="info@amarfabricators.in")
    address = models.TextField(default="Plot No. 412, Phase II, Vatva GIDC Industrial Estate, Ahmedabad – 382445, Gujarat, India")
    working_hours = models.CharField(max_length=120, default="Mon – Sat: 09:00 AM – 06:30 PM IST")
    map_embed_url = models.TextField(
        default="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3673.3155290860864!2d72.63960407479605!3d22.9754219180871!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x395e889ef8ef761d%3A0xb6ab435521ee6ad!2sAMAR%20FABRICATORS%20%26%20ENGINEERS!5e0!3m2!1sen!2sin!4v1716620082317!5m2!1sen!2sin"
    )
    # KPI counters
    kpi_years = models.CharField(max_length=30, default="40+")
    kpi_years_label = models.CharField(max_length=60, default="Years of Engineering")
    kpi_projects = models.CharField(max_length=30, default="350+")
    kpi_projects_label = models.CharField(max_length=60, default="Delivered Assemblies")
    kpi_clients = models.CharField(max_length=30, default="120+")
    kpi_clients_label = models.CharField(max_length=60, default="OEM & Global Clients")
    kpi_capacity = models.CharField(max_length=30, default="1000 T")
    kpi_capacity_label = models.CharField(max_length=60, default="Hydraulic Press Force")
    kpi_cmm = models.CharField(max_length=30, default="2400 mm")
    kpi_cmm_label = models.CharField(max_length=60, default="Portable CMM Range")
    hero_badge = models.CharField(max_length=120, default="EST. 1984  //  ISO 9001:2015  //  AHMEDABAD, INDIA")
    hero_headline = models.CharField(max_length=200, default="Forged in Precision. Built to Endure.")
    hero_subheadline = models.TextField(
        default="End-to-end engineering fabrication, heavy-duty CNC machining, robotic welding, and CMM-verified assemblies for Telecom, EV, Renewable Energy, and Oil & Gas OEMs worldwide."
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Site Setting"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return self.company_name

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Capability(models.Model):
    CATEGORY_CHOICES = [
        ("Machining", "Machining Process"),
        ("Joining", "Joining & Welding"),
        ("Forming", "Metal Forming"),
        ("Finishing", "Special Coating & Painting"),
        ("Quality", "Metrology & Inspection"),
    ]
    title = models.CharField(max_length=140)
    slug = models.SlugField(max_length=160, unique=True, blank=True)
    category = models.CharField(max_length=40, choices=CATEGORY_CHOICES, default="Machining")
    spec_badge = models.CharField(max_length=80, blank=True, help_text="e.g. UP TO 1000 TONS")
    short_summary = models.CharField(max_length=280)
    description = models.TextField()
    materials = models.CharField(max_length=255, blank=True, default="Carbon Steel, Stainless Steel (304/316), Aluminium")
    standards = models.CharField(max_length=200, blank=True, default="ISO 9001:2015, ASME Sec IX, EN 9606")
    image_path = models.CharField(max_length=255, blank=True, help_text="Static image path e.g. images/manu-cap-1.jpg")
    image_file = models.ImageField(upload_to="capabilities/", blank=True, null=True)
    is_featured = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["sort_order", "title"]
        verbose_name_plural = "Capabilities"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_image_url(self):
        if self.image_file:
            return self.image_file.url
        if self.image_path:
            return f"/static/{self.image_path}"
        return "/static/images/manu-cap-1.jpg"

    def __str__(self):
        return self.title


class Machine(models.Model):
    DEPARTMENT_CHOICES = [
        ("Machining", "CNC Machining"),
        ("Welding", "Welding & Fabrication"),
        ("Forming", "Metal Forming"),
        ("Finishing", "Coating & Blasting"),
        ("Quality", "Quality & CMM"),
    ]
    name = models.CharField(max_length=150)
    department = models.CharField(max_length=40, choices=DEPARTMENT_CHOICES, default="Machining")
    capacity_spec = models.CharField(max_length=180, help_text="e.g. Ø 1000 mm × 1500 mm")
    accuracy_tolerance = models.CharField(max_length=80, blank=True, default="±0.02 mm")
    quantity = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=40, default="Operational")
    notes = models.CharField(max_length=255, blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "department", "name"]

    def __str__(self):
        return f"{self.name} ({self.capacity_spec})"


class Industry(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    tagline = models.CharField(max_length=220, blank=True)
    description = models.TextField(blank=True)
    image_path = models.CharField(max_length=255, blank=True)
    image_file = models.ImageField(upload_to="industries/", blank=True, null=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]
        verbose_name_plural = "Industries"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_image_url(self):
        if self.image_file:
            return self.image_file.url
        if self.image_path:
            return f"/static/{self.image_path}"
        return "/static/images/tele.jpg"

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=180)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    industry = models.ForeignKey(Industry, on_delete=models.SET_NULL, null=True, blank=True, related_name="projects")
    client_sector = models.CharField(max_length=120, blank=True, help_text="e.g. Global Renewable OEM")
    location = models.CharField(max_length=120, default="Ahmedabad, Gujarat")
    year = models.CharField(max_length=10, default="2025")
    material = models.CharField(max_length=120, blank=True, default="IS 2062 E250 / SS 316L")
    weight_tonnage = models.CharField(max_length=60, blank=True, default="4.2 Tons")
    processes_used = models.CharField(max_length=255, blank=True, default="CNC VMC, GMAW Welding, Epoxy Coating, CMM")
    summary = models.CharField(max_length=320)
    details = models.TextField(blank=True)
    image_path = models.CharField(max_length=255, blank=True)
    image_file = models.ImageField(upload_to="projects/", blank=True, null=True)
    is_featured = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["sort_order", "-year", "title"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_image_url(self):
        if self.image_file:
            return self.image_file.url
        if self.image_path:
            return f"/static/{self.image_path}"
        return "/static/images/home-1.jpg"

    def __str__(self):
        return self.title


class ClientPartner(models.Model):
    name = models.CharField(max_length=120)
    sector = models.CharField(max_length=80, blank=True)
    logo_file = models.ImageField(upload_to="clients/", blank=True, null=True)
    is_featured = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name


class SupplyRegion(models.Model):
    location_name = models.CharField(max_length=100)
    state_or_country = models.CharField(max_length=100)
    deliveries_count = models.CharField(max_length=40, default="20+")
    is_hq = models.BooleanField(default=False)
    is_export = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "location_name"]

    def __str__(self):
        return f"{self.location_name}, {self.state_or_country}"


class BlogPost(models.Model):
    CATEGORY_CHOICES = [
        ("Fabrication", "Fabrication & Welding"),
        ("Machining", "CNC Machining"),
        ("Quality", "Quality & Metrology"),
        ("Industry", "Industry Trends"),
    ]
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    category = models.CharField(max_length=40, choices=CATEGORY_CHOICES, default="Fabrication")
    excerpt = models.CharField(max_length=300)
    content = models.TextField()
    read_time = models.CharField(max_length=30, default="4 min read")
    image_path = models.CharField(max_length=255, blank=True)
    image_file = models.ImageField(upload_to="blog/", blank=True, null=True)
    is_published = models.BooleanField(default=True)
    published_at = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ["-published_at", "-id"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_image_url(self):
        if self.image_file:
            return self.image_file.url
        if self.image_path:
            return f"/static/{self.image_path}"
        return "/static/images/home-2.jpg"

    def __str__(self):
        return self.title


class FAQ(models.Model):
    CATEGORY_CHOICES = [
        ("Capabilities", "Capabilities & Capacity"),
        ("Quality", "Quality & Inspection"),
        ("Materials", "Materials & Welding"),
        ("RFQ", "RFQs & Lead Time"),
        ("Export", "Export & Logistics"),
    ]
    category = models.CharField(max_length=40, choices=CATEGORY_CHOICES, default="Capabilities")
    question = models.CharField(max_length=280)
    answer = models.TextField()
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["category", "sort_order", "id"]
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"

    def __str__(self):
        return self.question


class JobOpening(models.Model):
    TYPE_CHOICES = [
        ("Full Time", "Full Time"),
        ("Contract", "Contract"),
        ("Apprenticeship", "Apprenticeship"),
    ]
    title = models.CharField(max_length=150)
    department = models.CharField(max_length=100, default="Production")
    job_type = models.CharField(max_length=40, choices=TYPE_CHOICES, default="Full Time")
    location = models.CharField(max_length=120, default="Vatva GIDC, Ahmedabad")
    experience = models.CharField(max_length=80, default="2–5 Years")
    salary_note = models.CharField(max_length=100, blank=True, default="Competitive / Experience-based")
    summary = models.CharField(max_length=280)
    description = models.TextField()
    requirements = models.TextField(help_text="One requirement per line")
    benefits = models.TextField(blank=True, help_text="One benefit per line")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-is_active", "-created_at"]

    def requirement_list(self):
        return [line.strip() for line in self.requirements.splitlines() if line.strip()]

    def benefit_list(self):
        return [line.strip() for line in self.benefits.splitlines() if line.strip()]

    def __str__(self):
        return self.title


class Contact(models.Model):
    STATUS_CHOICES = [
        ("New", "New"),
        ("Reviewed", "Reviewed"),
        ("Quoted", "Quoted"),
        ("Closed", "Closed"),
    ]
    fullname = models.CharField(max_length=120)
    company = models.CharField(max_length=140, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=20, default="")
    subject = models.CharField(max_length=180, blank=True, default="General Inquiry / RFQ")
    message = models.TextField(max_length=2000)
    attachment = models.FileField(upload_to="rfq_drawings/", blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="New")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    class Meta:
        ordering = ["-id"]
        verbose_name = "Inquiry / RFQ"
        verbose_name_plural = "Inquiries / RFQs"

    def __str__(self):
        return f"{self.fullname} - {self.subject}"


class Career(models.Model):
    STATUS_CHOICES = [
        ("New", "New"),
        ("Shortlisted", "Shortlisted"),
        ("Interview", "Interview"),
        ("Hired", "Hired"),
        ("Rejected", "Rejected"),
    ]
    job = models.ForeignKey(JobOpening, on_delete=models.SET_NULL, null=True, blank=True, related_name="applications")
    fullname = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20, default="")
    role_applied = models.CharField(max_length=140, blank=True)
    experience_summary = models.TextField(blank=True)
    cv = models.FileField(upload_to="cvs/")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="New")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    class Meta:
        ordering = ["-id"]
        verbose_name = "Job Application"
        verbose_name_plural = "Job Applications"

    def __str__(self):
        return f"{self.fullname} - {self.role_applied or self.email}"


class VendorRegistration(models.Model):
    STATUS_CHOICES = [
        ("Pending", "Pending Review"),
        ("Approved", "Approved Vendor"),
        ("Hold", "On Hold"),
        ("Rejected", "Rejected"),
    ]
    company_name = models.CharField(max_length=150)
    contact_person = models.CharField(max_length=120)
    phone = models.CharField(max_length=25)
    email = models.EmailField()
    supply_category = models.CharField(max_length=200)
    years_in_business = models.PositiveIntegerField(default=1)
    description = models.TextField(blank=True)
    gst_certificate = models.FileField(upload_to="vendors/", blank=True, null=True)
    udyam_certificate = models.FileField(upload_to="vendors/", blank=True, null=True)
    brochure = models.FileField(upload_to="vendors/", blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.company_name} ({self.supply_category})"


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-subscribed_at"]

    def __str__(self):
        return self.email


class MaterialGrade(models.Model):
    FAMILY_CHOICES = [
        ("Carbon Steel", "Carbon & Structural Steel"),
        ("Stainless Steel", "Stainless Steel"),
        ("Alloy Steel", "Alloy Steel"),
        ("Aluminium", "Aluminium Alloys"),
        ("Coating", "Surface Finish & Coating"),
    ]
    name = models.CharField(max_length=120)
    family = models.CharField(max_length=40, choices=FAMILY_CHOICES, default="Carbon Steel")
    standards = models.CharField(max_length=150, help_text="e.g. IS 2062 / ASTM A36 / EN S235")
    density_g_cm3 = models.CharField(max_length=30, blank=True, default="7.85")
    key_properties = models.CharField(max_length=220, blank=True, help_text="e.g. Yield 250 MPa · Tensile 410 MPa")
    welding_notes = models.CharField(max_length=220, blank=True, default="GMAW / GTAW / SMAW per approved WPS")
    typical_applications = models.CharField(max_length=255, blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "family", "name"]

    def __str__(self):
        return f"{self.name} ({self.family})"


class TechnicalDownload(models.Model):
    CATEGORY_CHOICES = [
        ("Brochure", "Company Profile & Brochure"),
        ("Quality", "ISO & Quality Certificates"),
        ("Machinery", "Equipment & Capacity Sheet"),
        ("Engineering", "Tolerances & Design Guides"),
        ("Welding", "WPS / PQR & Welding"),
    ]
    title = models.CharField(max_length=160)
    category = models.CharField(max_length=40, choices=CATEGORY_CHOICES, default="Brochure")
    file_code = models.CharField(max_length=40, blank=True, default="AF-DOC-01")
    summary = models.CharField(max_length=260)
    file_format = models.CharField(max_length=20, default="PDF")
    file_size = models.CharField(max_length=30, blank=True, default="1.2 MB")
    file_upload = models.FileField(upload_to="downloads/", blank=True, null=True)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "category", "title"]

    def __str__(self):
        return self.title

