from django.shortcuts import render

def dashboard(request):
    return render(request, 'dashboard.html')

def database(request):
    return render(request, 'database.html')

def login_view(request):
    return render(request, 'login.html')
