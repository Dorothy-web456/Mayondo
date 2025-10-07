from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from .forms import StaffAuthenticationForm, StaffForm
# from .models import Team

# Creating views
def register(request):
    if request.method == "POST":
        form = StaffForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/")
    else:
        form = StaffForm()
    context = {"form": form}
    return render(request, "registration.html", context)

def login_user(request):
    if request.method == "POST":
        form = StaffAuthenticationForm(request,data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("dashboard_view")
    else:
        form = StaffAuthenticationForm()
    context = {"form": form}
    return render(request, "login.html", context)

def logout_user(request):
    logout (request)
    return redirect ('/')

def team_list(request):
    teams = Team.objects.all()
    return render(request, "team_list.html", {"team": teams})

def team_create(request):
    if request.method == 'POST':
        form = TeamForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('team_list')
    else:
        form = TeamForm()
    context = {"form": form}
    return render(request, "team_form.html", context)

def team_edit(request, team_id):
    context = {"form": []}
    return render(request, "team_form.html", context)

def team_delete(request, team_id):
    pass