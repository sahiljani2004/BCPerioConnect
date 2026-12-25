from django.conf import settings
from django.db import models

class PatientRecord(models.Model):
    patient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="clinical_records")
    recorded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="records_created")
    summary = models.TextField()
    clinical_notes = models.TextField(blank=True)
    attachment = models.FileField(upload_to="patient_records/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Record for {self.patient} ({self.created_at:%Y-%m-%d})"
