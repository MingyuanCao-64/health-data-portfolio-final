from django.db import models

class ClinicalStudy(models.Model):
   # Define options for research stages
    PHASE_CHOICES = [
        ('Phase 1', 'Phase I'),
        ('Phase 2', 'Phase II'),
        ('Phase 3', 'Phase III'),
        ('Phase 4', 'Phase IV'),
    ]

    # NCT ID is the unique identifier for clinical trials
    nct_id = models.CharField(max_length=20, unique=True, verbose_name="NCT Identifier")
    title = models.CharField(max_length=500, verbose_name="Study Title")
    condition = models.CharField(max_length=200, verbose_name="Medical Condition")
    phase = models.CharField(max_length=20, choices=PHASE_CHOICES, default='Phase 1')
    status = models.CharField(max_length=100, verbose_name="Recruitment Status")
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = "Clinical Studies"