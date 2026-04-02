from django.shortcuts import render
from .models import Student

def home(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')
        address = request.POST.get('address')
        roll = request.POST.get('roll')

        Student.objects.create(
            name=name,
            email=email,
            age=age,
            address=address,
            roll=roll
        )

    return render(request, "home.html")


def about(request):
    return render(request, "about.html")


def contact(request):
    return render(request, "contact.html")


def login(request):
    return render(request, "login.html")