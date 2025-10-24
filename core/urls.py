# core/urls.py

# Importe 're_path' em vez de apenas 'path'
from django.urls import re_path
from . import views

urlpatterns = [
    # Rotas baseadas em Expressão Regular (Regex)
    re_path(r'^numero/(?P<numero>\d{1,5})/$', views.mostra_numero, name='mostra_numero'),
]