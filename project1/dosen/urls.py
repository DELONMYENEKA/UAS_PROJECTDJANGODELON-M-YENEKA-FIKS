from django.urls import path
from . import views

app_name = 'dosen'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('list/', views.dosen_list, name='dosen_list'),
    path('input/', views.dosen_input, name='dosen_input'),
    path('edit/<int:id>/', views.dosen_edit, name='dosen_edit'),
    path('delete/<int:id>/', views.dosen_delete, name='dosen_delete'),
    path('detail/<int:id>/', views.dosen_detail, name='dosen_detail'),
]
