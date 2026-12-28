
from rest_framework import viewsets
from AccountApp.serializers import SpecialitySerializer
from .models import Speciality


class SpecialityViewSet(viewsets.ModelViewSet):
    queryset = Speciality.objects.all()
    serializer_class = SpecialitySerializer