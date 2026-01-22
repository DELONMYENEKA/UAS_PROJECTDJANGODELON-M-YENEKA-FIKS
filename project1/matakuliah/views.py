from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from django.http import HttpResponse
import csv
from .models import Matakuliah, MatakuliahMahasiswa
from mahasiswa.models import Mahasiswa
from .forms import MatakuliahForm, MatakuliahMahasiswaForm


@login_required(login_url='/admin/login/')
def matakuliah_list(request):
    """List semua matakuliah dengan search dan pagination"""
    query = request.GET.get('search', '').strip()
    qs = Matakuliah.objects.select_related('dosen_mk').all()
    
    if query:
        qs = qs.filter(
            Q(nama_mk__icontains=query) |
            Q(kode_mk__icontains=query) |
            Q(dosen_mk__nama__icontains=query)
        )
    
    # Pagination
    page = request.GET.get('page', 1)
    paginator = Paginator(qs.order_by('kode_mk'), 10)
    try:
        page_obj = paginator.page(page)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)
    
    context = {
        'page_obj': page_obj,
        'matakuliah_list': page_obj.object_list,
        'search_query': query,
        'total_matakuliah': qs.count(),
    }
    return render(request, 'matakuliah/list.html', context)


@login_required(login_url='/admin/login/')
def matakuliah_export_csv(request):
    """Export data matakuliah ke CSV"""
    query = request.GET.get('search', '').strip()
    qs = Matakuliah.objects.select_related('dosen_mk').all()
    
    if query:
        qs = qs.filter(
            Q(nama_mk__icontains=query) |
            Q(kode_mk__icontains=query) |
            Q(dosen_mk__nama__icontains=query)
        )
    
    qs = qs.order_by('kode_mk')
    
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="data_matakuliah.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['No', 'Kode MK', 'Nama Matakuliah', 'SKS', 'Semester', 'Dosen', 'Jumlah Mahasiswa'])
    
    for i, matakuliah in enumerate(qs, 1):
        writer.writerow([
            i,
            matakuliah.kode_mk,
            matakuliah.nama_mk,
            matakuliah.sks,
            matakuliah.semester,
            matakuliah.dosen_mk.nama if matakuliah.dosen_mk else '-',
            matakuliah.mahasiswa_set.count(),
        ])
    
    return response


@login_required(login_url='/admin/login/')
def matakuliah_input(request):
    """Form input matakuliah baru"""
    if request.method == 'POST':
        form = MatakuliahForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Data matakuliah berhasil tersimpan")
            return redirect('matakuliah:matakuliah_list')
    else:
        form = MatakuliahForm()
    
    context = {
        'form': form,
        'title': 'Input Data Matakuliah',
    }
    return render(request, 'matakuliah/form.html', context)


@login_required(login_url='/admin/login/')
def matakuliah_edit(request, id):
    """Edit data matakuliah"""
    matakuliah = get_object_or_404(Matakuliah, id=id)
    
    if request.method == 'POST':
        form = MatakuliahForm(request.POST, instance=matakuliah)
        if form.is_valid():
            form.save()
            messages.success(request, f'Data matakuliah {matakuliah.nama_mk} berhasil diperbarui')
            return redirect('matakuliah:matakuliah_list')
    else:
        form = MatakuliahForm(instance=matakuliah)
    
    context = {
        'form': form,
        'matakuliah': matakuliah,
        'title': f'Edit Data Matakuliah - {matakuliah.nama_mk}',
    }
    return render(request, 'matakuliah/form.html', context)


@login_required(login_url='/admin/login/')
def matakuliah_delete(request, id):
    """Hapus data matakuliah"""
    matakuliah = get_object_or_404(Matakuliah, id=id)
    
    if request.method == 'POST':
        nama = matakuliah.nama_mk
        matakuliah.delete()
        messages.success(request, f'Data matakuliah {nama} berhasil dihapus')
        return redirect('matakuliah:matakuliah_list')
    
    context = {
        'matakuliah': matakuliah,
        'title': f'Hapus Data Matakuliah - {matakuliah.nama_mk}',
    }
    return render(request, 'matakuliah/confirm_delete.html', context)


@login_required(login_url='/admin/login/')
def matakuliah_detail(request, id):
    """Detail data matakuliah dan daftar mahasiswa yang mengambil"""
    matakuliah = get_object_or_404(Matakuliah, id=id)
    mahasiswa_list = matakuliah.mahasiswa_set.all()
    
    context = {
        'matakuliah': matakuliah,
        'mahasiswa_list': mahasiswa_list,
        'total_mahasiswa': mahasiswa_list.count(),
        'title': f'Detail Matakuliah - {matakuliah.nama_mk}',
    }
    return render(request, 'matakuliah/detail.html', context)


@login_required(login_url='/admin/login/')
def tambah_mahasiswa_ke_matakuliah(request, id):
    """Tambah mahasiswa ke matakuliah"""
    matakuliah = get_object_or_404(Matakuliah, id=id)
    
    if request.method == 'POST':
        mahasiswa_id = request.POST.get('mahasiswa')
        if mahasiswa_id:
            try:
                mahasiswa = Mahasiswa.objects.get(id=mahasiswa_id)
                obj, created = MatakuliahMahasiswa.objects.get_or_create(
                    matakuliah=matakuliah,
                    mahasiswa=mahasiswa
                )
                if created:
                    messages.success(request, f'{mahasiswa.nama} berhasil ditambahkan ke {matakuliah.nama_mk}')
                else:
                    messages.warning(request, f'{mahasiswa.nama} sudah terdaftar di {matakuliah.nama_mk}')
            except Mahasiswa.DoesNotExist:
                messages.error(request, 'Mahasiswa tidak ditemukan')
        return redirect('matakuliah:matakuliah_detail', id=id)
    
    # Ambil mahasiswa yang belum terdaftar di matakuliah ini
    mahasiswa_terdaftar = matakuliah.mahasiswa_set.values_list('id', flat=True)
    mahasiswa_list = Mahasiswa.objects.exclude(id__in=mahasiswa_terdaftar)
    
    context = {
        'matakuliah': matakuliah,
        'mahasiswa_list': mahasiswa_list,
        'title': f'Tambah Mahasiswa - {matakuliah.nama_mk}',
    }
    return render(request, 'matakuliah/tambah_mahasiswa.html', context)


@login_required(login_url='/admin/login/')
def hapus_mahasiswa_dari_matakuliah(request, matakuliah_id, mahasiswa_id):
    """Hapus mahasiswa dari matakuliah"""
    mm = get_object_or_404(MatakuliahMahasiswa, matakuliah_id=matakuliah_id, mahasiswa_id=mahasiswa_id)
    mahasiswa_nama = mm.mahasiswa.nama
    matakuliah_nama = mm.matakuliah.nama_mk
    
    mm.delete()
    messages.success(request, f'{mahasiswa_nama} berhasil dihapus dari {matakuliah_nama}')
    return redirect('matakuliah:matakuliah_detail', id=matakuliah_id)
