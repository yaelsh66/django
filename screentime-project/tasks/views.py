from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import UpdateView, CreateView, DeleteView
from .models import Task
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404

class TasksListView(ListView):
    model = Task
    template_name = 'task_list.html'

    # Rewrite get_context_data to add my_tasks_list to the context.
    # my_tasks_list - Will include the tasks by user.
    def get_context_data(self, **kwargs):
        context = super(TasksListView, self).get_context_data(**kwargs)
        try:
            my_tasks_list = Task.objects.filter(user=self.request.user)
            context['my_tasks_list'] = my_tasks_list
        except:
            pass

        return context
