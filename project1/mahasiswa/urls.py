from django.urls import path
from . import views

app_name = 'mahasiswa'

urlpatterns = [
    path('list/', views.mahasiswa_list, name='mahasiswa_list'),
    path('input/', views.mahasiswa_input, name='mahasiswa_input'),
    path('edit/<int:id>/', views.mahasiswa_edit, name='mahasiswa_edit'),
    path('delete/<int:id>/', views.mahasiswa_delete, name='mahasiswa_delete'),
    path('detail/<int:id>/', views.mahasiswa_detail, name='mahasiswa_detail'),
    path('export/csv/', views.mahasiswa_export_csv, name='mahasiswa_export_csv'),
]
