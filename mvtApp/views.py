from django.shortcuts import render
from .models import Student
from django.http import HttpResponse
# Create your views here.
def home(request):
    if request.method == 'POST':
        data=request.POST
        nm=data['name'] #sujan
        age=data['age'] #88
        email=data['email'] #sujan@gmail.com
        message=data['message'] #hello
        
        user=Student(name=nm,age=age,email=email,message=message)
        user.save()
        return HttpResponse("form is submiited")
        
    return render(request,'home.html')

def show(request):
    data=Student.objects.exclude(name="sagar")
    return render(request,'show.html',{'data':data})
