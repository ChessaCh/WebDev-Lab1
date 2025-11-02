from django.shortcuts import render, redirect, get_object_or_404
from rest_framework import generics
from basic_api.models import DRFPost, Dosen, Mahasiswa
from basic_api.serializers import DRFPostSerializer, DosenSerializer, MahasiswaSerializer

def dashboard_view(request):
    """Dashboard view to display DRFPost data in card format"""
    posts = DRFPost.objects.all().order_by('-uploaded')
    context = {
        'posts': posts
    }
    return render(request, 'dashboardbuku.html', context)

class API_objects(generics.ListCreateAPIView):
    queryset=DRFPost.objects.all()
    serializer_class=DRFPostSerializer

class API_objects_detail(generics.RetrieveUpdateDestroyAPIView):
    queryset=DRFPost.objects.all()
    serializer_class=DRFPostSerializer

class DosenListView(generics.ListCreateAPIView):
    queryset=Dosen.objects.all()
    serializer_class=DosenSerializer

class DosenDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset=Dosen.objects.all()
    serializer_class=DosenSerializer

class MahasiswaListView(generics.ListCreateAPIView):
    queryset=Mahasiswa.objects.all()
    serializer_class=MahasiswaSerializer

class MahasiswaDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset=Mahasiswa.objects.all()
    serializer_class=MahasiswaSerializer

def edit_post_view(request, post_id):
    post = get_object_or_404(DRFPost, id=post_id)
    
    if request.method == 'POST':
        # Get form data
        post.nama = request.POST.get('nama')
        post.author = request.POST.get('author')
        post.rating = request.POST.get('rating')
        
        # Handle image upload
        if 'image' in request.FILES:
            post.image = request.FILES['image']
        
        # Save the updated post
        post.save()
        
        # Redirect back to dashboard
        return redirect('dashboard')
    
    # For GET requests, display the edit form
    return render(request, 'edit_post.html', {'post': post})

def add_post_view(request):
    if request.method == 'POST':
        # Create a new post with form data
        new_post = DRFPost(
            nama=request.POST.get('name'),
            author=request.POST.get('author'),
            rating=request.POST.get('rating')
        )
        
        # Handle image upload
        if 'image' in request.FILES:
            new_post.image = request.FILES['image']
        
        # Save the new post
        new_post.save()
        
        # Redirect back to dashboard
        return redirect('dashboard')
    
    # For GET requests, display the add form
    return render(request, 'add_post.html')