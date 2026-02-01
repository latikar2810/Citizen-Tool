from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import SignupForm
from .utils import get_login_redirect

# Create your views here.
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            redirect_name = get_login_redirect(user)
            return redirect(redirect_name)
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, "accounts.html")

def logout_view(request):
    logout(request)
    return redirect('login')



def signup_view(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("user_dashboard")
    else:
        form = SignupForm()

    return render(request, "signup.html", {"form": form})
    