# setup/urls.py
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render # Certifique-se de importar o render para a rota temporária funcionar

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # O erro provavelmente estava aqui. Confirme se está escrito "accounts.urls" com o "s" no final.
    path('accounts/', include('accounts.urls')), 
    
    # Rota temporária para evitar erro no redirect do login/register
    path('', lambda request: render(request, 'base.html'), name='chat_home'), 
]