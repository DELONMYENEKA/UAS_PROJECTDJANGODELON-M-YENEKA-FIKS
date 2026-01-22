from django.db import models
from django.utils import timezone
class Mahasiswa(models.Model):
    nama = models.CharField(max_length=100)
    npm = models.CharField(max_length=20)
    email = models.EmailField()
    nomor_hp = models.CharField(max_length=20, blank=True, null=True)
    def __str__(self):
        return f"{self.nama} ({self.npm})"

