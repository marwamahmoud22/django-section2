from django.shortcuts import render
from django.http import HttpResponse,HttpResponseNotFound
# Create your views here.
challenges_dict = {
        "january": "Start a daily journal.",
        "february": "Read one book.",
        "march": "Walk 10,000 steps daily.",
        "april": "Drink 2 liters of water every day.",
        "may": "Practice meditation for 10 minutes daily.",
        "june": "Write one blog post per week.",
        "july": "Wake up at 6 AM every day.",
        "august": "Learn a new programming concept weekly.",
        "september": "Limit social media to 30 minutes daily.",
        "october": "Cook one new recipe per week.",
        "november": "Practice gratitude daily.",
        "december": "Reflect on the year and plan goals."
    }


def index(request,month):
 redirect_month=challenges_dict[month]
 return HttpResponse(redirect_month)