#here below is multiple views
#from django.http import HttpResponse

#def print_hello(request):
    #return HttpResponse("<h1>Hello World</h1><p>This is my first Django project</p>")

#def about(request):
    #return HttpResponse('abouttt')

#def contact(request):
    #return HttpResponse('contacttt')
# # Create your views here.



#here below is adding httml templates with render function 
#from urllib import request
#from django.shortcuts import render
#def home(request):
   # return render(request,'print_hello/home.html',{'name':'Student','age':20,'city':'Bangalore','usn':'1SI24CS413'})

#below is dynamic urls
from django.http import HttpResponse

def student(request, id):
    return HttpResponse(f"Student ID: {id}") #http://127.0.0.1:8000/student/101/

