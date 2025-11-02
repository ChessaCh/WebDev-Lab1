from rest_framework import serializers
from basic_api.models import DRFPost, Dosen, Mahasiswa

class DRFPostSerializer(serializers.ModelSerializer):
    class Meta:
        model=DRFPost
        fields='__all__'

class DosenSerializer(serializers.ModelSerializer):
    class Meta:
        model=Dosen
        fields='__all__'

class MahasiswaSerializer(serializers.ModelSerializer):
    class Meta:
        model=Mahasiswa
        fields='__all__'