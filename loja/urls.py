from django.http import HttpResponse
from django.contrib import admin
from django.urls import path

from . import views

def index(request):
    print('')
    return HttpResponse("Hello, world. You're at the polls index.")

urlpatterns = [
    path('', views.loja, name='loja'),
    path('carrinho/', views.carrinho, name='carrinho'),
    path('adicionar/<int:produto_id>/', views.adicionar_carrinho, name='adicionar_carrinho'),
    path('remover/<int:produto_id>/', views.remover_carrinho, name='remover_carrinho'),
]
