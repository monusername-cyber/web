from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from accountApp.models import Speciality

# Create your views here.
def home(req, name):
    return HttpResponse(f"<h1>Welcome {name}!!!</h1>")


class ListSpecialityView(ListView):
    model = Speciality
    template_name = "Accounts/list.html"
    context_object_name = "specialities"


class AddSpecialityView(CreateView):
    model = Speciality
    template_name = "Accounts/form.html"
    fields = "__all__"
    success_url = reverse_lazy('listspecialities')


def detailspeciality(request, id):
    try:
        speciality = Speciality.objects.get(pk=id)
        list_doc = speciality.doctors.all()
    except Speciality.DoesNotExist:
        raise Http404("Speciality does not exist")
    return render(
        request,
        "Accounts/detail_speciality.html",
        {'speciality': speciality, 'list_doc': list_doc},
    )