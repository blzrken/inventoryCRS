from django.db import models

class InventoryItem(models.Model):
    year_awarded = models.IntegerField()
    status = models.CharField(max_length=50)
    project_name = models.TextField()  # Changed to TextField for unlimited length
    project_owner = models.CharField(max_length=500)  # Increased from 255 to 500
    end_user = models.CharField(max_length=500)  # Increased from 255 to 500
    contract_no = models.CharField(max_length=200)  # Increased from 100 to 200
    service = models.CharField(max_length=200)  # Increased from 100 to 200
    start_date = models.CharField(max_length=20)  # Use CharField first for flexible import, can convert to DateField later
    end_date = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.project_name} ({self.status})"
