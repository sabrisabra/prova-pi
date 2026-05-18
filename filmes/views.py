from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'filmes/home.html')

def lista_filme(request):
    return render(request, 'filmes/lista.html')

def detalhe_filme(request):
    return render(request, 'filmes/detalhe.html')