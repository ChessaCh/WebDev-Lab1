from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("dosen-only/", views.dosen_only_view, name="dosen-only"),
    path("nilai-mahasiswa/", views.nilai_mahasiswa_view, name="nilai-mahasiswa"),
    path("tambah-nilai/", views.tambah_nilai_view, name="tambah-nilai"),
    path("edit-nilai/<int:nilai_id>/", views.edit_nilai_view, name="edit-nilai"),
]