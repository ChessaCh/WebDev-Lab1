from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from .forms import LoginForm, NilaiForm
from .models import Profile, MataKuliah, Nilai
# Create your views here.

def login_view(request):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    
    form=LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user=authenticate(
            request,
            username=form.cleaned_data["username"],
            password=form.cleaned_data["password"],
        )
        
        if user:
            login(request, user)
            messages.success(request, "Berhasil masuk cuy")
            return redirect('accounts:dashboard')
        else:
            messages.error(request, "Gagal masuk bro, username atau password salah")
    return render(request, "accounts/login.html", {"forms": form})

def logout_view(request):
    logout(request)
    messages.success(request, "Berhasil keluar, sampai jumpa lagi!")
    return redirect('accounts:login')

@login_required
def dashboard(request):
    role=getattr(getattr(request.user, 'profile', None), 'role', "MAHASISWA")
    return render(request, "accounts/dashboard.html", {"role": role})

@user_passes_test(lambda u: getattr(getattr(u, 'profile', None), 'role', None) == 'DOSEN', login_url='accounts:dashboard')
def dosen_only_view(request):
    return render(request, "accounts/dosen_only.html")
    
@user_passes_test(lambda u: getattr(getattr(u, 'profile', None), 'role', None) == 'DOSEN', login_url='accounts:dashboard')
def nilai_mahasiswa_view(request):
    # Get all matakuliah taught by the current dosen
    matakuliah_list = MataKuliah.objects.filter(dosen=request.user)
    
    # Get all nilai for these matakuliah
    nilai_list = Nilai.objects.filter(matakuliah__in=matakuliah_list).select_related('mahasiswa', 'matakuliah')
    
    # Group nilai by mahasiswa
    mahasiswa_nilai = {}
    for nilai in nilai_list:
        if nilai.mahasiswa not in mahasiswa_nilai:
            mahasiswa_nilai[nilai.mahasiswa] = []
        mahasiswa_nilai[nilai.mahasiswa].append(nilai)
    
    context = {
        'mahasiswa_nilai': mahasiswa_nilai,
        'matakuliah_list': matakuliah_list
    }
    
    return render(request, "accounts/nilai_mahasiswa.html", context)

@login_required
@user_passes_test(lambda u: getattr(getattr(u, 'profile', None), 'role', None) == 'DOSEN', login_url='accounts:dashboard')
def tambah_nilai_view(request):
    if request.method == 'POST':
        form = NilaiForm(request.POST, dosen=request.user)
        if form.is_valid():
            nilai = form.save(commit=False)
            nilai.save()
            messages.success(request, "Nilai berhasil ditambahkan!")
            return redirect('accounts:nilai-mahasiswa')
    else:
        form = NilaiForm(dosen=request.user)
    
    return render(request, "accounts/form_nilai.html", {
        'form': form,
        'title': 'Tambah Nilai Mahasiswa',
        'action': 'Tambah'
    })

@login_required
@user_passes_test(lambda u: getattr(getattr(u, 'profile', None), 'role', None) == 'DOSEN', login_url='accounts:dashboard')
def edit_nilai_view(request, nilai_id):
    nilai = get_object_or_404(Nilai, id=nilai_id)
    
    # Verify that this dosen teaches the course for this grade
    if nilai.matakuliah.dosen != request.user:
        messages.error(request, "Anda tidak memiliki akses untuk mengedit nilai ini!")
        return redirect('accounts:nilai-mahasiswa')
    
    if request.method == 'POST':
        form = NilaiForm(request.POST, instance=nilai, dosen=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Nilai berhasil diperbarui!")
            return redirect('accounts:nilai-mahasiswa')
    else:
        form = NilaiForm(instance=nilai, dosen=request.user)
    
    return render(request, "accounts/form_nilai.html", {
        'form': form,
        'title': 'Edit Nilai Mahasiswa',
        'action': 'Simpan'
    })