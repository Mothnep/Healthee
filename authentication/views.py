from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login as auth_login, authenticate
from django.contrib.auth.models import User


# Create your views here.

@login_required(login_url='login')
def homepage(request):
    return render(request, 'homepage.html')


def register(request):
    #Get all attributes
    if request.method == 'POST':
        first_name= request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        password = request.POST.get('password')

        #Check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        #Create User object with attributes
        user = User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username
        )

        #Set password for user and save all the data
        user.set_password(password)
        user.save()
        
        #Directly Log in and redirect to dashboard
        auth_login(request, user)
        return redirect('account')
    return render(request, 'register.html')


def login(request):
    #If entries are submitted, otherwise just render the template
    if request.method == 'POST': 
        #Extract data
        username = request.POST.get('username')
        password = request.POST.get('password')

        #Check if username is present in Db
        if not User.objects.filter(username=username).exists(): 
            messages.error(request, "Invalid Username")
            return redirect('login')
        
        #Checks for valid credentials
        user = authenticate(username=username, password=password)

        #Already checked for valid username, this now essentially checks password
        if user is not None:
            auth_login(request, user)
            messages.success("Successfully logged in")
            return redirect('dashboard')
        else:
            #If want to be more precise in If statement -> user.objects.filter(username=username).exists()
            messages.error("Invalid Password")
            return redirect('login')
        
    return render(request, 'login.html')
    