from django.shortcuts import render
from django.http import Http404, HttpResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from AccountApp.models import Doctor
# Create your views here.
def home(req, name):
    return HttpResponse(f"Hello {name}")
'''

def listDoctors(request):
    liste=Doctor.objects.all()
    return render(request,'accounts/liste.html',
                  {'doctors': liste}) 
'''
class ListDoctorsView(ListView):
    model=Doctor
    template_name='accounts/liste.html'
    context_object_name='doctors'

class AddDoctorView(CreateView):
    model=Doctor
    template_name='accounts/liste.html'
    fields= '__all__'
    success_url= reverse_lazy('listedoctors')


def detailDoctor(req,id):
    try:
        doctor = Doctor.objects.get(pk=id)
        liste_app=doctor.appointements.all()
    except Doctor.DoesNotExist:
        return Http404("Doctor not found")
    
    liste_app=doctor.appointements.all()
    return render(req,'accounts/detail_doctor.html',
                  {'doc':doctor , 'liste':liste_app
                   })