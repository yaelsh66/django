from django.db import models
from django.contrib.auth import get_user_model
from django.shortcuts import reverse

class Task(models.Model):
    title = models.CharField(max_length=256, null=True)
    #foreign key must have on delete. when deleting user CASCADE deletes all related Tasks.
    user =  models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    category = models.CharField(max_length=256)
    
    description = models.TextField(max_length=1000, blank=True)
    created = models.DateField(auto_now_add=True)
    taskTimeSpent = models.IntegerField(default=0)
    important = models.BooleanField(default=False)
    TVtime = models.IntegerField(default=0)
    
    # To see the task name in the db, instead of it's serial number
    def __str__(self):
        return self.title
