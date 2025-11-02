from django import forms
from django.contrib.auth.models import User
from .models import MataKuliah, Nilai

class LoginForm(forms.Form):
    username = forms.CharField(label="Username", max_length=150)
    password = forms.CharField(label="Password", widget=forms.PasswordInput(attrs={'class': 'form-control'}))

class NilaiForm(forms.ModelForm):
    mahasiswa = forms.ModelChoiceField(
        queryset=User.objects.filter(profile__role='MAHASISWA'),
        label="Mahasiswa",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    class Meta:
        model = Nilai
        fields = ['mahasiswa', 'matakuliah', 'nilai', 'semester', 'tahun_ajaran']
        widgets = {
            'matakuliah': forms.Select(attrs={'class': 'form-control'}),
            'nilai': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'semester': forms.TextInput(attrs={'class': 'form-control'}),
            'tahun_ajaran': forms.TextInput(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        dosen = kwargs.pop('dosen', None)
        super(NilaiForm, self).__init__(*args, **kwargs)
        
        # Filter matakuliah to only show courses taught by this dosen
        if dosen:
            self.fields['matakuliah'].queryset = MataKuliah.objects.filter(dosen=dosen)