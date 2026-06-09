from django.urls import path
from . import views
from django.views.generic import RedirectView

urlpatterns = [

    path('', views.index, name='index'),

    path('mahasiswa/', views.daftar_mahasiswa, name='daftar_mahasiswa'),

    path('mahasiswa/tambah/', views.tambah_mahasiswa, name='tambah_mahasiswa'),

    path('mahasiswa/edit/<int:id>/', views.edit_mahasiswa, name='edit_mahasiswa'),

    path('mahasiswa/hapus/<int:id>/', views.hapus_mahasiswa, name='hapus_mahasiswa'),

    path('', RedirectView.as_view(url='daftar/')),


]