from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("accounts/", include("accounts.urls")),
    path("treatments/", include("treatments.urls")),
    path("appointments/", include("appointments.urls")),
    path("patient-records/", include("patient_records.urls")),
    path("referrals/", include("referrals.urls")),
    path("staff/", include("staff.urls")),
    path("administration/", include("administration.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
