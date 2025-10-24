# config/urls.py

from django.contrib import admin
from django.urls import path, include  # <-- 'include' é essencial para conectar o App 'core'

urlpatterns = [
    # Rota para a interface de administração
    path('admin/', admin.site.urls),
    
    # Rota que conecta todas as URLs do seu App 'core' à raiz do projeto.
    path('', include('core.urls')), 
]