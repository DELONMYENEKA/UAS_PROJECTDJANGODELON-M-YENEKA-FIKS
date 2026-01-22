from django.db import models
from dosen.models import Dosen
from mahasiswa.models import Mahasiswa


class Matakuliah(models.Model):
    nama_mk = models.CharField(max_length=150, verbose_name='Nama Matakuliah')
    kode_mk = models.CharField(max_length=30, unique=True, verbose_name='Kode Matakuliah')
    sks = models.IntegerField(verbose_name='SKS (Satuan Kredit Semester)')
    semester = models.IntegerField(verbose_name='Semester')
    dosen_mk = models.ForeignKey(Dosen, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Dosen')
    
    class Meta:
        db_table = 'matakuliah'
        verbose_name = 'Matakuliah'
        verbose_name_plural = 'Matakuliah'
        ordering = ['kode_mk']
    
    def __str__(self):
        return f"{self.nama_mk} ({self.kode_mk})"


class MatakuliahMahasiswa(models.Model):
    """Many-to-Many relationship between Matakuliah and Mahasiswa"""
    matakuliah = models.ForeignKey(Matakuliah, on_delete=models.CASCADE, related_name='mahasiswa_set')
    mahasiswa = models.ForeignKey(Mahasiswa, on_delete=models.CASCADE, related_name='matakuliah_set')
    nilai = models.CharField(max_length=2, blank=True, null=True, verbose_name='Nilai')
    
    class Meta:
        db_table = 'matakuliah_mahasiswa'
        unique_together = ('matakuliah', 'mahasiswa')
        verbose_name = 'Mahasiswa dalam Matakuliah'
        verbose_name_plural = 'Mahasiswa dalam Matakuliah'
    
    def __str__(self):
        return f"{self.mahasiswa.nama} - {self.matakuliah.nama_mk}"
