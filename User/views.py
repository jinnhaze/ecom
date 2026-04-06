from django.contrib.auth.password_validation import password_changed
from django.shortcuts import render,redirect
from  .models import Users
from django.contrib.auth import authenticate,login

def register(request):
    if request.method == 'POST':  #its like giving the data
        username = request.POST.get('username')
        phone = request.POST.get('phone')
        password = request.POST.get('password')

        if Users.objects.filter(username=username).exists(): #filtering the username if the username is already exists
            return render(request,'Register.html',
                          {'error' : 'username already exists'})
        user = Users.objects.create_user(username=username,password=password) #its like saving the data to the database
        user.phone =phone
        user.save()
        return redirect('Login.html')
    return render(request,'Register.html')

def Login(request):
    if request.method=='POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username,password=password) #this is for checking the hashed passwords
        if user is not None :  #it means the user is found
            login(request,user) #the session engine that give the login
            return redirect('home')
        else :
            return render(request,'login.html',
            {'error':'invalid username or password'})
    return render(request,'login.html')


def home(request):
    return render(request,'home.html')



