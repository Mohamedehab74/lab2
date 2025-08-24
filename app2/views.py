from django.shortcuts import render

def quotes(request):
    context = {
        "quotes": [
            "The only limit to our realization of tomorrow is our doubts of today.",
            "In the middle of every difficulty lies opportunity.",
            "Success is not final, failure is not fatal: it is the courage to continue that counts."
        ]
    }
    return render(request, "app2/quotes.html", context)
