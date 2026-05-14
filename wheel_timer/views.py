from django.shortcuts import render

def home(request):
    return render(request, 'wheel_timer/wheel_timer.html')