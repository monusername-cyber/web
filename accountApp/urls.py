from django.urls import path

from .views import (
    AddSpecialityView,
    ListSpecialityView,
    detailspeciality,
    home,
)


urlpatterns = [
    path('home/<str:name>/', home, name='home.Page'),
    path('specialities/', ListSpecialityView.as_view(), name='listspecialities'),
    path('specialities/create/', AddSpecialityView.as_view(), name='addSpeciality'),
    path('specialities/<int:id>/', detailspeciality, name='detailspeciality'),
]