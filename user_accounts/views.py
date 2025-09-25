from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login
from .forms import SignUpForm
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages

# Create your views here.

def user_info(request):
    return render(request, 'user_accounts/userinfo.html', { })


# Create your views here.
def login_user(request):
    if request.method == "POST":
        username= request.POST['username']
        password= request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request,user)
            messages.success(request, ("You have been Logged in..."))
            return redirect ('storehome')
        else:
            messages.success(request, ("Username or Password incorrect...Please try again"))
            return redirect ('login_user')
    else:
        return render( request, 'user_accounts/login.html', {'title': 'Sign in'})


def register_user(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password1"]
            
            # Log in user automatically after registration
            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, "You have registered successfully! Welcome!")
            return redirect('storehome')
        else:
            messages.error(request, "There was a problem registering. Please try again.")
            return redirect('register_user')
    else:
        form = SignUpForm()
        return render(request, 'user_accounts/register.html', {
            'form': form, 
            'title': 'Join With Us'
        })


def logout_user(request):
    logout(request)
    messages.success(request, 'Logged out...Thank you!')
    return redirect('storehome')
