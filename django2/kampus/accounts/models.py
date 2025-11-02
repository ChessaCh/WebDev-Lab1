from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Profile(models.Model):
    ROLE_CHOICES = (
        ('MAHASISWA', 'Mahasiswa'),
        ('DOSEN', 'Dosen'),
    )
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='MAHASISWA')
    
    def __str__(self):
        return f"{self.user.username} ({self.get_role_display()})"
        
    def is_mahasiswa(self):
        return self.role == 'MAHASISWA'
        
    def is_dosen(self):
        return self.role == 'DOSEN'

class MataKuliah(models.Model):
    kode = models.CharField(max_length=10, unique=True)
    nama = models.CharField(max_length=100)
    dosen = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'profile__role': 'DOSEN'}, related_name='matakuliah')
    
    def __str__(self):
        return f"{self.kode} - {self.nama}"

class Nilai(models.Model):
    mahasiswa = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'profile__role': 'MAHASISWA'}, related_name='nilai_set')
    matakuliah = models.ForeignKey(MataKuliah, on_delete=models.CASCADE, related_name='nilai_set')
    nilai = models.DecimalField(max_digits=5, decimal_places=2)
    semester = models.CharField(max_length=20)
    tahun_ajaran = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ('mahasiswa', 'matakuliah', 'semester', 'tahun_ajaran')
        
    def __str__(self):
        return f"{self.mahasiswa.username} - {self.matakuliah.nama} - {self.nilai}"
