from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login , logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from .models import Task
from .forms import TaskForm


# Create your views here.
def login(request):
    if request.method   == "POST":
        form = AuthenticationForm(request , data = request.POST)
        if form.is_valid():
            auth_login(request , form.get_user())
            return redirect("home")
    else : 
            form = AuthenticationForm()
    return render(request , "login.html", {"form": form})

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request , user)
            return redirect("home")
    else: 
        form = UserCreationForm()
    return render(request , "register.html", {"form" : form})


def logout(request):
    auth_logout(request)
    return redirect("login")

@login_required(login_url="login")
def home(request):
    return redirect("task_list.html")

@login_required(login_url="login")
def task_list(request):
    tasks = Task.objects.filter( owner = request.user)
    return render(request , "task_list.html", {"tasks" : tasks})

@login_required(login_url="login")
def task_create(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            task.save()
            return redirect("task_list")
        else:
            form = TaskForm()
        return render(request , "task_form.html", {"form" : form})

