from django.shortcuts import render

def game(request):
    return render(request, "app3/game.html")