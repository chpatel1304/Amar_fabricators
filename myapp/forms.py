from django import forms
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
    MaterialGrade,
    TechnicalDownload,
)


class StyledModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            widget = field.widget
            if isinstance(widget, forms.CheckboxInput):
                widget.attrs.setdefault("class", "cms-checkbox")
            elif isinstance(widget, forms.FileInput):
                widget.attrs.setdefault("class", "cms-file")
            elif isinstance(widget, forms.Select):
                widget.attrs.setdefault("class", "cms-input")
            elif isinstance(widget, forms.Textarea):
                widget.attrs.setdefault("class", "cms-textarea")
                widget.attrs.setdefault("rows", 4)
            else:
                widget.attrs.setdefault("class", "cms-input")


class SiteSettingForm(StyledModelForm):
    class Meta:
        model = SiteSetting
        fields = [
            "company_name", "short_name", "tagline", "established_year", "iso_certification",
            "phone", "whatsapp", "email", "address", "working_hours", "map_embed_url",
            "hero_badge", "hero_headline", "hero_subheadline",
            "kpi_years", "kpi_years_label",
            "kpi_projects", "kpi_projects_label",
            "kpi_clients", "kpi_clients_label",
            "kpi_capacity", "kpi_capacity_label",
            "kpi_cmm", "kpi_cmm_label",
        ]


class CapabilityForm(StyledModelForm):
    class Meta:
        model = Capability
        fields = [
            "title", "slug", "category", "spec_badge", "short_summary",
            "description", "materials", "standards", "image_path",
            "image_file", "is_featured", "sort_order",
        ]


class MachineForm(StyledModelForm):
    class Meta:
        model = Machine
        fields = [
            "name", "department", "capacity_spec", "accuracy_tolerance",
            "quantity", "status", "notes", "sort_order",
        ]


class IndustryForm(StyledModelForm):
    class Meta:
        model = Industry
        fields = ["name", "slug", "tagline", "description", "image_path", "image_file", "sort_order"]


class ProjectForm(StyledModelForm):
    class Meta:
        model = Project
        fields = [
            "title", "slug", "industry", "client_sector", "location", "year",
            "material", "weight_tonnage", "processes_used", "summary",
            "details", "image_path", "image_file", "is_featured", "sort_order",
        ]


class ClientPartnerForm(StyledModelForm):
    class Meta:
        model = ClientPartner
        fields = ["name", "sector", "logo_file", "is_featured", "sort_order"]


class SupplyRegionForm(StyledModelForm):
    class Meta:
        model = SupplyRegion
        fields = ["location_name", "state_or_country", "deliveries_count", "is_hq", "is_export", "sort_order"]


class BlogPostForm(StyledModelForm):
    class Meta:
        model = BlogPost
        fields = [
            "title", "slug", "category", "excerpt", "content",
            "read_time", "image_path", "image_file", "is_published",
        ]


class FAQForm(StyledModelForm):
    class Meta:
        model = FAQ
        fields = ["category", "question", "answer", "sort_order", "is_active"]


class JobOpeningForm(StyledModelForm):
    class Meta:
        model = JobOpening
        fields = [
            "title", "department", "job_type", "location", "experience",
            "salary_note", "summary", "description", "requirements", "benefits", "is_active",
        ]


class MaterialGradeForm(StyledModelForm):
    class Meta:
        model = MaterialGrade
        fields = [
            "name", "family", "standards", "density_g_cm3",
            "key_properties", "welding_notes", "typical_applications", "sort_order",
        ]


class TechnicalDownloadForm(StyledModelForm):
    class Meta:
        model = TechnicalDownload
        fields = [
            "title", "category", "file_code", "summary",
            "file_format", "file_size", "file_upload", "is_active", "sort_order",
        ]
