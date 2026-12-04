"""Rotas do projeto. Cada app registra as suas próprias rotas nas tarefas seguintes."""
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("admin/", admin.site.urls),
]
