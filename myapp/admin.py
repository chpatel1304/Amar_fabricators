from django.contrib import admin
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

admin.site.register(MaterialGrade)
admin.site.register(TechnicalDownload)

admin.site.register(SiteSetting)
admin.site.register(Capability)
admin.site.register(Machine)
admin.site.register(Industry)
admin.site.register(Project)
admin.site.register(ClientPartner)
admin.site.register(SupplyRegion)
admin.site.register(BlogPost)
admin.site.register(FAQ)
admin.site.register(JobOpening)
admin.site.register(Contact)
admin.site.register(Career)
admin.site.register(VendorRegistration)
admin.site.register(NewsletterSubscriber)
