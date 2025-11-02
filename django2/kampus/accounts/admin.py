from django.contrib import admin
from .models import Profile, MataKuliah, Nilai
# Register your models here.

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role')
    list_filter = ('role',)
    search_fields = ("user__username", "user__email")

@admin.register(MataKuliah)
class MataKuliahAdmin(admin.ModelAdmin):
    list_display = ('kode', 'nama', 'dosen')
    list_filter = ('dosen',)
    search_fields = ('nama', 'kode')

@admin.register(Nilai)
class NilaiAdmin(admin.ModelAdmin):
    list_display = ('mahasiswa', 'matakuliah', 'nilai', 'semester', 'tahun_ajaran')
    list_filter = ('semester', 'tahun_ajaran')
    search_fields = ('mahasiswa__username', 'matakuliah__nama')
    list_per_page = 20