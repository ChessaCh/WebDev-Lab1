from django.contrib import admin
from basic_api.models import DRFPost
from basic_api.models import Dosen
from basic_api.models import Mahasiswa

# Register your models here.
admin.site.register(DRFPost)
admin.site.register(Dosen)
admin.site.register(Mahasiswa)