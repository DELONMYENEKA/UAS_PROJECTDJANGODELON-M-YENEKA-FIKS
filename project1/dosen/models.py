from django.db import models
from django.utils import timezone


class Dosen(models.Model):
    id = models.BigAutoField(primary_key=True)
    nama = models.CharField(max_length=150)
    nidn = models.CharField(max_length=30, blank=True, null=True)
    fakultas = models.CharField(max_length=100, blank=True)
    email = models.EmailField(blank=True, null=True)
    nomor_hp = models.CharField(max_length=20, blank=True, null=True)
    alamat = models.TextField(blank=True, null=True)
    homebase = models.CharField(max_length=150, blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.nama}"

    class Meta:
        db_table = 'dosen'
        managed = False
