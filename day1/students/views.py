from django.shortcuts import render,redirect
from django.http import HttpResponse

# Create your views here.
def showdata(request):
     if request.method == "POST":
        name = request.POST.get("student_name")
        return render(request, "home.html", {"result": name})


    # name="john"
    # return render(request, 'home.html',{'name':name})
    # name={'city':'hyd','age':23}
    # return render(request, 'home.html',{'name':name})
    # name=[{'name':'john','age':23},{'name':'jesy','age':15}]
    
     return render(request, 'home.html')
