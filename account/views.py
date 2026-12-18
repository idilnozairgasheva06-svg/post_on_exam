from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User



def register_field(request):
    if request.method == 'POST':
        username=request.POST.get('username', '').strip()
        password1=request.POST.get('password1', '')
        password2=request.POST.get('password2', '')

        error=None
        if not username or not password1:
            error='Username and password are required!'
        elif len(password1)<4:
            error='Password should have at least 4 characters!'
        elif password1!=password2:
            error='Passwords do not match each other!'
        elif User.objects.filter(username=username):
            error='Username is taken'

        if error:
            return render(request, 'register.html', {'error': error, "username": username})

        user = User.objects.create_user(username=username, password=password1)
        login(request, user)
        return redirect("login")
    return render(request, 'register.html')

def login_field(request):
    if request.method=='POST':
        username=request.POST.get('username', '')
        password=request.POST.get('password', '')

        user=authenticate(request, username=username, password=password)

        if user is None:
            return render(request, 'login.html', {'error': 'Invalid username or password', 'username': username})

        login(request, user)
        return redirect('list_posts')
    return render(request, 'login.html')

def logout_field(request):
    if request.method == 'POST':
        logout(request)
    return render(request, 'login.html')

