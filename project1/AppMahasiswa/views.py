from django.shortcuts import render
from django.http import HttpResponse
from mahasiswa.models import Mahasiswa
from dosen.models import Dosen
from matakuliah.models import Matakuliah, MatakuliahMahasiswa
from django.db.models import Count
import json

def index(request):
    """
    Home page untuk aplikasi manajemen mahasiswa.
    Menampilkan landing page yang profesional dengan statistik.
    """
    total_mahasiswa = Mahasiswa.objects.count()
    total_dosen = Dosen.objects.count()
    total_matakuliah = Matakuliah.objects.count()
    
    # Data untuk grafik distribusi matakuliah
    matakuliah_data = Matakuliah.objects.values('nama_mk').annotate(count=Count('mahasiswa_set')).order_by('-count')
    
    # Data untuk grafik semester
    semester_data = Matakuliah.objects.values('semester').annotate(count=Count('id')).order_by('semester')
    
    # Data untuk grafik distribusi dosen
    dosen_data = Dosen.objects.annotate(mk_count=Count('matakuliah')).values('nama', 'mk_count').order_by('-mk_count')[:5]
    
    # Prepare data for charts
    matakuliah_labels = [item['nama_mk'][:20] for item in matakuliah_data]
    matakuliah_counts = [item['count'] for item in matakuliah_data]
    
    semester_labels = [f"Semester {int(item['semester'])}" for item in semester_data]
    semester_counts = [item['count'] for item in semester_data]
    
    dosen_labels = [item['nama'][:15] for item in dosen_data]
    dosen_counts = [item['mk_count'] for item in dosen_data]

    # SKS distribution (jumlah matakuliah per SKS)
    sks_data = Matakuliah.objects.values('sks').annotate(count=Count('id')).order_by('sks')
    sks_labels = [str(item['sks']) + ' SKS' for item in sks_data]
    sks_counts = [item['count'] for item in sks_data]

    # Dosen per fakultas (abaikan fakultas kosong/null)
    fakultas_data = Dosen.objects.exclude(fakultas__isnull=True).exclude(fakultas='').values('fakultas').annotate(count=Count('id')).order_by('-count')
    fakultas_labels = [item['fakultas'] for item in fakultas_data]
    fakultas_counts = [item['count'] for item in fakultas_data]

    # Matakuliah assigned vs unassigned (ada dosen atau belum)
    assigned_count = Matakuliah.objects.filter(dosen_mk__isnull=False).count()
    unassigned_count = Matakuliah.objects.filter(dosen_mk__isnull=True).count()

    # Top 5 matakuliah by enrollment (already sorted matakuliah_data)
    top_matkul = list(matakuliah_data[:5])
    top_matkul_labels = [item['nama_mk'][:25] for item in top_matkul]
    top_matkul_counts = [item['count'] for item in top_matkul]
    
    context = {
        'app_name': 'Sistem Manajemen Data Mahasiswa',
        'app_version': '1.0.0',
        'total_mahasiswa': total_mahasiswa,
        'total_dosen': total_dosen,
        'total_matakuliah': total_matakuliah,
        'matakuliah_labels': json.dumps(matakuliah_labels),
        'matakuliah_counts': json.dumps(matakuliah_counts),
        'semester_labels': json.dumps(semester_labels),
        'semester_counts': json.dumps(semester_counts),
        'dosen_labels': json.dumps(dosen_labels),
        'dosen_counts': json.dumps(dosen_counts),
        'sks_labels': json.dumps(sks_labels),
        'sks_counts': json.dumps(sks_counts),
        'fakultas_labels': json.dumps(fakultas_labels),
        'fakultas_counts': json.dumps(fakultas_counts),
        'assigned_count': json.dumps(assigned_count),
        'unassigned_count': json.dumps(unassigned_count),
        'top_matkul_labels': json.dumps(top_matkul_labels),
        'top_matkul_counts': json.dumps(top_matkul_counts),
    }
    return render(request, 'index.html', context)
