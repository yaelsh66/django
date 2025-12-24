from django.urls import path
from . import views

app_name='tasks'

urlpatterns = [
    #tasks
    # list view
    path('task_list', views.TasksListView.as_view(),
        name='task_list'),
    # detail views
    
    # CRUD
    # Create
    
    # Update
    
    # Delete
    

]