from django.urls import path
from . import views

app_name = 'matakuliah'

urlpatterns = [
    path('list/', views.matakuliah_list, name='matakuliah_list'),
    path('export-csv/', views.matakuliah_export_csv, name='matakuliah_export_csv'),
    path('input/', views.matakuliah_input, name='matakuliah_input'),
    path('edit/<int:id>/', views.matakuliah_edit, name='matakuliah_edit'),
    path('delete/<int:id>/', views.matakuliah_delete, name='matakuliah_delete'),
    path('detail/<int:id>/', views.matakuliah_detail, name='matakuliah_detail'),
    path('detail/<int:id>/tambah-mahasiswa/', views.tambah_mahasiswa_ke_matakuliah, name='tambah_mahasiswa'),
    path('detail/<int:matakuliah_id>/hapus-mahasiswa/<int:mahasiswa_id>/', views.hapus_mahasiswa_dari_matakuliah, name='hapus_mahasiswa'),
]
