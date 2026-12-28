from django.urls import path
from .views import *
from django.contrib.auth.views import LoginView
from django.contrib.auth.views import LoginView, LogoutView
urlpatterns = [
    path('home/<str:name>/',home,name='homePage'),
    path('doctors/',ListDoctorView.as_view(),name='listedoctors'),
    path('doctors/<int:id>',detailDoctor,
         name='detaildoctor'),
    path('doctors/create/',AddDoctorView.as_view(),
                  name='createdoctor'),
     path('patients/', ListPatient.as_view(),name='listepatient'),
     path('patients/<int:user_id>/rendezvous', MesRdvs.as_view(),name='listeRendezVousByPatient'),
     path('patients/<int:pk>/rendezvous/update', UpdateRdvView.as_view(),name='updateRDVByPatient'),
     path('patients/<int:pk>/rendezvous/delete', DeleteAppointement.as_view(),name='deleteRDVByPatient'),
     path('login/', LoginView.as_view(
         template_name='accounts/login_form.html'
     ), name='login'),
     path('logout/', LogoutView.as_view(), name='logout'),
     path('patients/register/', PatientCreationView.as_view(), name='patient_register')
]