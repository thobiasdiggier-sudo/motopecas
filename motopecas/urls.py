"""
URL configuration for motopecas project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from core.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicial, name='inicial'),
    path('produtos/', produtos, name='produtos'),
    path('cadastrar_produtos/', cadastrar_produtos, name='cadastrar_produtos'),
    path('editar_produto/<int:id>/', editar_produto, name='editar_produto'),
    path('excluir_produto/<int:id>/', excluir_produto, name='excluir_produto'),
    path('realizar_pedido/<int:id>/', realizar_pedido, name='realizar_pedido'),
    path('pedidos/', pedidos, name='pedidos'),
    path('editar_pedido/<int:id>/', editar_pedido, name='editar_pedido'),
    path('cancelar_pedido/<int:id>/', cancelar_pedido, name='cancelar_pedido'),
    path('cadastrar_motos/', cadastrar_motos, name='cadastrar_motos'),
    path('conserto/', conserto, name='conserto'),
    path('editar_conserto/<int:id>/', editar_conserto, name='editar_conserto'),
    path('excluir_conserto/<int:id>/', excluir_conserto, name='excluir_conserto'),
    path('cadastro/', cadastro, name='cadastro'),
    path('login/', entrar, name='entrar'),
    path('logout/', sair, name='sair'),
    path('perfil/', perfil, name='perfil'),
]
