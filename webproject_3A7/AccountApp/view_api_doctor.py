
from rest_framework import viewsets
from AccountApp.serializer_doctor import DoctorSerializer
from AccountApp.serializers import SpecialitySerializer
from .models import Doctor


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer