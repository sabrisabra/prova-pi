from django.urls import path
from . import views

app_name = 'filmes'

urlpatterns = [
    path('', views.home, name='home'),
    path('lista/', views.lista_filme, name='lista'),
    path('detalhe/', views.detalhe_filme, name='detalhe'),
]
