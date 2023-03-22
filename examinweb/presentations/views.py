from django.shortcuts import render

def home(request):
    # TODO
    return render(request, 'index.html')


def about(request):
    # TODO
    return render(request, 'presentations/about.html')


def tutoriel(request):
    # TODO
    return render(request, 'presentations/tutoriel.html')