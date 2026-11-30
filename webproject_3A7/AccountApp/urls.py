from django.urls import path
from .views import AddDoctorView, listDoctors
from AccountApp.views import home
urlpatterns = [
    path('home/<str:name>/',home,name='homepage'),
    path('doctors/', ListDoctorsView.as_view(), name='listedoctors'),
    path('doctors/<int:id>/', detailDoctor, name='detaildoctor'),
    path('doctors/create/', AddDoctorView.as_view(), name='createdoctor'),
]