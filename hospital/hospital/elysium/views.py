from http.client import HTTPResponse

from django.shortcuts   import render, redirect,HttpResponse

from .models import Appointment


# Create your views here.
def homepage(request):
    return render (request, 'homepage.html')
def about(request):
    return render(request,'aboutus.html')
def contact(request):
    return render(request,'contact.html')
def departments(request):
    return render(request,'departments.html')
def new(request):
    return render(request,'new .html')
def appointments(request):
    return render(request,'appointment.html')
def success(request):
    return render(request,'success.html')



# def book_appointment(request):
#     if request.method == 'POST':
#         return redirect('success_page')
#     return render(request, 'appointment.html')

from django.shortcuts import render, redirect
from .forms import AppointmentForm

def bookingview(request):
    turfs=Appointment.objects.all()
    if request.method == 'POST':
       form=AppointmentForm(request.POST)
       if form.is_valid():
             form.save()
       #       return redirect('success')

    else:
       form=AppointmentForm()
    return render(request,'appointment.html',{'form':form})

