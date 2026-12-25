from django.conf import settings
from django.db import models

class StaffProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="staff_profile")
    designation = models.CharField(max_length=100)
    department = models.CharField(max_length=100, blank=True)
    profile_photo = models.ImageField(upload_to="staff/", blank=True, null=True)

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} — {self.designation}"
