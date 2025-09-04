from django.http import HttpResponse
from django.contrib import admin
from django.urls import path, include

from loja import views as LojaView

def index(request):
    print('')
    return HttpResponse("Hello, world. You're at the polls index.")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('loja/', include('loja.urls')),    
    path('', index),
]
