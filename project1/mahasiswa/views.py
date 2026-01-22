from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from django.http import HttpResponse
import csv
from .models import Mahasiswa
from .forms import MahasiswaForm

@login_required(login_url='/admin/login/')
def mahasiswa_list(request):
    """List semua mahasiswa dengan search dan pagination"""
    query = request.GET.get('search', '').strip()
    qs = Mahasiswa.objects.all()
    
    if query:
        qs = qs.filter(
            Q(nama__icontains=query) |
            Q(npm__icontains=query) |
            Q(email__icontains=query)
        )
    
    # Pagination
    page = request.GET.get('page', 1)
    paginator = Paginator(qs.order_by('nama'), 10)
    try:
        page_obj = paginator.page(page)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)
    
    context = {
        'page_obj': page_obj,
        'mahasiswa_list': page_obj.object_list,
        'search_query': query,
        'total_mahasiswa': qs.count(),
    }
    return render(request, 'mahasiswa/list.html', context)

@login_required(login_url='/admin/login/')
def mahasiswa_input(request):
    """Form input mahasiswa baru"""
    if request.method == 'POST':
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Data mahasiswa berhasil tersimpan")
            return redirect('mahasiswa:mahasiswa_list')
    else:
        form = MahasiswaForm()
    
    context = {
        'form': form,
        'title': 'Input Data Mahasiswa',
    }
    return render(request, 'mahasiswa/form.html', context)

@login_required(login_url='/admin/login/')
def mahasiswa_edit(request, id):
    """Edit data mahasiswa"""
    mahasiswa = get_object_or_404(Mahasiswa, id=id)
    
    if request.method == 'POST':
        form = MahasiswaForm(request.POST, instance=mahasiswa)
        if form.is_valid():
            form.save()
            messages.success(request, f'Data mahasiswa {mahasiswa.nama} berhasil diperbarui')
            return redirect('mahasiswa:mahasiswa_list')
    else:
        form = MahasiswaForm(instance=mahasiswa)
    
    context = {
        'form': form,
        'mahasiswa': mahasiswa,
        'title': f'Edit Data Mahasiswa - {mahasiswa.nama}',
    }
    return render(request, 'mahasiswa/form.html', context)

@login_required(login_url='/admin/login/')
def mahasiswa_delete(request, id):
    """Hapus data mahasiswa"""
    mahasiswa = get_object_or_404(Mahasiswa, id=id)
    
    if request.method == 'POST':
        nama = mahasiswa.nama
        mahasiswa.delete()
        messages.success(request, f'Data mahasiswa {nama} berhasil dihapus')
        return redirect('mahasiswa:mahasiswa_list')
    
    context = {
        'mahasiswa': mahasiswa,
        'title': f'Hapus Data Mahasiswa - {mahasiswa.nama}',
    }
    return render(request, 'mahasiswa/confirm_delete.html', context)

@login_required(login_url='/admin/login/')
def mahasiswa_detail(request, id):
    """Detail data mahasiswa dan matakuliah yang diambil"""
    mahasiswa = get_object_or_404(Mahasiswa, id=id)
    matakuliah_list = mahasiswa.matakuliah_set.all()
    context = {
        'mahasiswa': mahasiswa,
        'matakuliah_list': matakuliah_list,
        'total_matakuliah': matakuliah_list.count(),
        'title': f'Detail Mahasiswa - {mahasiswa.nama}',
    }
    return render(request, 'mahasiswa/detail.html', context)

@login_required(login_url='/admin/login/')
def mahasiswa_export_csv(request):
    """Ekspor data mahasiswa ke CSV"""
    query = request.GET.get('search', '').strip()
    qs = Mahasiswa.objects.all()
    
    if query:
        qs = qs.filter(
            Q(nama__icontains=query) |
            Q(npm__icontains=query) |
            Q(email__icontains=query)
        )
    
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="data_mahasiswa.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['NPM', 'Nama', 'Email', 'Nomor HP'])
    
    for mahasiswa in qs.order_by('nama'):
        writer.writerow([
            mahasiswa.npm,
            mahasiswa.nama,
            mahasiswa.email or '-',
            mahasiswa.nomor_hp or '-',
        ])
    
    return response
