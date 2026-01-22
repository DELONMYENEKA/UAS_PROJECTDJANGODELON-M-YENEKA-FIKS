from django.contrib import admin
from .models import Matakuliah, MatakuliahMahasiswa


class MatakuliahMahasiswaInline(admin.TabularInline):
    model = MatakuliahMahasiswa
    extra = 1
    fields = ['mahasiswa', 'nilai']


@admin.register(Matakuliah)
class MatakuliahAdmin(admin.ModelAdmin):
    list_display = ['kode_mk', 'nama_mk', 'sks', 'semester', 'dosen_mk', 'jumlah_mahasiswa']
    list_filter = ['semester', 'sks']
    search_fields = ['nama_mk', 'kode_mk']
    inlines = [MatakuliahMahasiswaInline]
    
    def jumlah_mahasiswa(self, obj):
        return obj.mahasiswa_set.count()
    jumlah_mahasiswa.short_description = 'Jumlah Mahasiswa'


@admin.register(MatakuliahMahasiswa)
class MatakuliahMahasiswaAdmin(admin.ModelAdmin):
    list_display = ['mahasiswa', 'matakuliah', 'nilai']
    list_filter = ['matakuliah__semester', 'matakuliah']
    search_fields = ['mahasiswa__nama', 'matakuliah__nama_mk']
