from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, "core/inicio.html")

def about(request):
    return render(request, "core/about.html")

def faq(request):
    return render(request, "core/faq.html")

def price(request):
    return render(request, "core/price.html")