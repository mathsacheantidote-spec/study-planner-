from django.db import models


from django.conf import settings
# Subject: name, color, owner
# Task: title, description, subject, priority (low/medium/high), status (todo/doing/done), deadline, created_at, owner

# Create your models here.
class Subject(models.Model):
    name = models.CharField(max_length = 120)
    color = models.CharField(max_length=100)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete= models.CASCADE)
    def __str__(self):
        return self.name
class Task(models.Model):
    title = models.CharField(max_length=100)
    subject = models.ForeignKey(Subject , on_delete= models.SET_NULL, null=True, blank= True)
    PRIORITY =[
        ("low" , "Low"),
        ("medium" , "Medium"),
        ("high" , "High"),
    ]
    priority = models.CharField(max_length=10 , choices= PRIORITY, default = "low" )
    created_at = models.DateTimeField(auto_now_add= True)
    STATUS = [
        ("todo", "To do"),
          ("doing", "Doing"),
           ( "done" ,"Done")
           ]
    status =models.CharField(max_length= 15 , choices= STATUS, default= "todo")
    description  = models.TextField(blank=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL , on_delete= models.CASCADE)
    deadline = models.DateTimeField(null= True, blank=True)
    def __str__(self):
            return self.title