from django.contrib import admin
from .models import Mahasiswa
from dosen.models import Dosen


@admin.register(Mahasiswa)
class MahasiswaAdmin(admin.ModelAdmin):
    list_display = ("nama", "npm", "email", "nomor_hp")

