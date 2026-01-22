from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from .models import Dosen
from .forms import DosenForm


@login_required(login_url='/admin/login/')
def dashboard(request):
    """Dashboard utama untuk dosen"""
    total_dosen = Dosen.objects.count()
    recent_dosen = Dosen.objects.order_by('-created_at')[:5]
    
    context = {
        'total_dosen': total_dosen,
        'recent_dosen': recent_dosen,
    }
    return render(request, 'dosen/dashboard.html', context)


@login_required(login_url='/admin/login/')
def dosen_list(request):
    """List semua dosen dengan search dan pagination"""
    query = request.GET.get('search', '').strip()
    qs = Dosen.objects.all()
    
    if query:
        qs = qs.filter(
            Q(nama__icontains=query) |
            Q(nidn__icontains=query) |
            Q(fakultas__icontains=query) |
            Q(email__icontains=query) |
            Q(homebase__icontains=query)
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
        'dosen_list': page_obj.object_list,
        'search_query': query,
        'total_dosen': qs.count(),
    }
    return render(request, 'dosen/list.html', context)


@login_required(login_url='/admin/login/')
def dosen_input(request):
    """Form input dosen baru"""
    pesan = ""
    if request.method == 'POST':
        form = DosenForm(request.POST)
        if form.is_valid():
            form.save()
            pesan = "Data dosen berhasil tersimpan"
            form = DosenForm()
    else:
        form = DosenForm()
    
    context = {
        'form': form,
        'pesan': pesan,
        'title': 'Input Data Dosen',
    }
    return render(request, 'dosen/form.html', context)


@login_required(login_url='/admin/login/')
def dosen_edit(request, id):
    """Edit data dosen"""
    dosen = get_object_or_404(Dosen, id=id)
    
    if request.method == 'POST':
        form = DosenForm(request.POST, instance=dosen)
        if form.is_valid():
            form.save()
            messages.success(request, f'Data dosen {dosen.nama} berhasil diperbarui')
            return redirect('dosen:dosen_list')
    else:
        form = DosenForm(instance=dosen)
    
    context = {
        'form': form,
        'dosen': dosen,
        'title': f'Edit Data Dosen - {dosen.nama}',
    }
    return render(request, 'dosen/form.html', context)


@login_required(login_url='/admin/login/')
def dosen_delete(request, id):
    """Hapus data dosen"""
    dosen = get_object_or_404(Dosen, id=id)
    
    if request.method == 'POST':
        nama = dosen.nama
        dosen.delete()
        messages.success(request, f'Data dosen {nama} berhasil dihapus')
        return redirect('dosen:dosen_list')
    
    context = {
        'dosen': dosen,
        'title': f'Hapus Data Dosen - {dosen.nama}',
    }
    return render(request, 'dosen/confirm_delete.html', context)


@login_required(login_url='/admin/login/')
def dosen_detail(request, id):
    """Detail data dosen dan matakuliah yang diampu"""
    dosen = get_object_or_404(Dosen, id=id)
    matakuliah_list = dosen.matakuliah_set.all()
    context = {
        'dosen': dosen,
        'matakuliah_list': matakuliah_list,
        'total_matakuliah': matakuliah_list.count(),
        'title': f'Detail Dosen - {dosen.nama}',
    }
    return render(request, 'dosen/detail.html', context)
