from django.shortcuts import render
import datetime

def home(request):
    context = {
        "message": "welcome to home page",
        "today": datetime.date.today()
    }
    return render(request, "app1/home.html", context)