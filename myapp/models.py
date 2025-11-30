from django.db import models

# Create your models here.
class Course(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    duration = models.IntegerField()  # duration in hours

    def __str__(self):
        return(self.title)
    
class Trainer(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()
    year = models.IntegerField()  # years of experience

    def __str__(self):
        return(self.name)
    
class Announcement(models.Model):
    title = models.CharField(max_length=200)
    message = models.TextField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return(self.title)