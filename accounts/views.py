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
        # First, handle special Volunteer login
        if username == "Volunteer" and password == "1234":
            request.session['is_volunteer'] = True
            request.session['volunteer_username'] = "Volunteer"
            # Default volunteer tab: Development
            request.session['volunteer_authority'] = 'Development'
            # No message here to avoid red text on login screen
            return redirect('volunteer_dashboard')

        # Normal Django auth for Admin / Authority / User
        user = authenticate(request, username=username, password=password)
        if user is not None:
            # Clear any volunteer flags if present
            request.session.pop('is_volunteer', None)
            request.session.pop('volunteer_username', None)
            request.session.pop('volunteer_authority', None)
            login(request, user)
            redirect_name = get_login_redirect(user)
            return redirect(redirect_name)

        messages.error(request, 'Invalid username or password.')
    return render(request, "accounts.html")

def logout_view(request):
    # Clear both Django auth and any volunteer session flags
    logout(request)
    request.session.pop('is_volunteer', None)
    request.session.pop('volunteer_username', None)
    request.session.pop('volunteer_authority', None)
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
    