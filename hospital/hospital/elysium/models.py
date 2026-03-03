from django.db import models

class Appointment(models.Model):
    team_name = models.CharField(max_length=100)
    speciality = models.CharField(max_length=100,default='cardio')
    time = models.CharField(max_length=100,default='00:00:00')
    date = models.CharField(max_length=100,default='2025')
    doctor = models.CharField(max_length=100,default='doctor')
    # email = models.EmailField()
    # phone = models.CharField(max_length=15)
    # hospital = models.CharField(max_length=100)
    # department = models.CharField(max_length=100)
    # doctor = models.CharField(max_length=100, blank=True)
    # date = models.DateField()
    # time = models.TimeField()
    # message = models.TextField(blank=True)
    #
    # def __str__(self):
    #     return f"{self.name} - {self.date} at {self.time}"