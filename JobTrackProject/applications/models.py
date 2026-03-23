from django.db import models
from django.utils.text import slugify

# Job Application Model
class JobApplication(models.Model):
    company_name = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    application_date = models.DateField()
    status_choices = [
        ('Applied', 'Applied'),
        ('Interview', 'Interview'),
        ('Selected', 'Selected'),
        ('Rejected', 'Rejected'),
    ]
    status = models.CharField(max_length=20, choices=status_choices, default='Applied')
    notes = models.TextField(blank=True, null=True)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.company_name}-{self.role}")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.company_name} - {self.role}"