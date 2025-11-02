from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns
from basic_api import views

urlpatterns = [
    path('basic/',views.API_objects.as_view()),
    path('basic/<int:pk>/',views.API_objects_detail.as_view()),
    path('dosen/',views.DosenListView.as_view()),
    path('dosen/<int:pk>/',views.DosenDetailView.as_view()),
    path('mahasiswa/',views.MahasiswaListView.as_view()),
    path('mahasiswa/<int:pk>/',views.MahasiswaDetailView.as_view()),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('edit/<int:post_id>/', views.edit_post_view, name='edit_post'),
    path('add/', views.add_post_view, name='add_post'),
]

urlpatterns = format_suffix_patterns(urlpatterns)
