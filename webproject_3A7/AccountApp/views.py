from django.shortcuts import render,get_object_or_404
from django.urls import reverse_lazy,reverse
from django.http import HttpResponse,Http404
from .models import Doctor,Patient
from AppointementApp.models import Appointement
from AppointementApp.forms import AppointmentForm
from django.views.generic import ListView,CreateView,UpdateView,DeleteView
from .forms import InscriptionPatientForm
# Create your views here.
def home(req,name):
    return HttpResponse(f"Hello {name}")
'''
def listDoctor(request):
    liste=Doctor.objects.all()
    return render(request, 'accounts/liste.html', {
        'doctors': liste
    })'''
class ListDoctorView(ListView):
    model=Doctor
    template_name='accounts/liste.html'
    context_object_name ='doctors'

class AddDoctorView(CreateView):
    model=Doctor
    template_name='accounts/form.html'
    fields= '__all__'
    success_url = reverse_lazy('listedoctors')
def detailDoctor(req,id):
    try:
        doctor=Doctor.objects.get(pk=id)
        liste_app=doctor.appointements.all()
    except Doctor.DoesNotExist:
        raise Http404("le docteur n'existe pas")
    return render(req,'accounts/detail_doctor.html', {
        'doc':doctor , 'liste':liste_app
    })

class ListPatient(ListView):
    model=Patient
    template_name='accounts/liste_patient.html'
    context_object_name ='patients'
class MesRdvs(ListView):
    #model=Appointement
    context_object_name ='listerendezvous'
    template_name='accounts/RendezVousbyPatient.html'
    def get_queryset(self):
        self.patient= get_object_or_404(Patient,pk=self.kwargs['user_id'])
        return (Appointement.objects.filter(patient=self.patient)
                .select_related('doctor'))
    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['patient']=self.patient
        return context
class UpdateRdvView(UpdateView):
    model =Appointement
    #fields=['appointment_date','status']
    form_class = AppointmentForm
    template_name ='accounts/rdv_patient_form.html'
    def get_success_url(self):
        return reverse('listeRendezVousByPatient', args=[self.object.patient_id])
class DeleteAppointement(DeleteView):
    model =Appointement
    template_name ='accounts/confirm_rdv.html'
    def get_success_url(self):
        return reverse('listeRendezVousByPatient', args=[self.object.patient_id])

class PatientCreationView(CreateView):
    model=Patient
    template_name='accounts/forms_patient.html'
    form_class = InscriptionPatientForm
    success_url = reverse_lazy('login')