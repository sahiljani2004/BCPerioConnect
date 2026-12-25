from django.conf import settings
from django.db import models

class Referral(models.Model):
    class Status(models.TextChoices):
        RECEIVED = "RECEIVED", "Received"
        UNDER_REVIEW = "UNDER_REVIEW", "Under review"
        ACCEPTED = "ACCEPTED", "Accepted"
        CLOSED = "CLOSED", "Closed"

    patient_name = models.CharField(max_length=160)
    patient_email = models.EmailField(blank=True)
    referring_dentist = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="referrals_sent")
    reason = models.TextField()
    supporting_file = models.FileField(upload_to="referrals/", blank=True, null=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.RECEIVED)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Referral: {self.patient_name} ({self.status})"
