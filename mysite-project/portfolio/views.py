from django.shortcuts import render
from .models import Project
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import UpdateView, CreateView, DeleteView
# Create your views here.

def project_list(request):
    projects = Project.objects.all()
    context = {'projects': projects}
    return render(request, 'portfolio/project_list.html', context)

# This class takes the model (Project) and create form with it's fields
class ProjectCreateView(CreateView):
    model = Project
    fields = ['title', 'descreption']
