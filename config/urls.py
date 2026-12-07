"""Rotas do projeto. Cada app registra as suas próprias rotas nas tarefas seguintes."""

from django.contrib import admin
from django.urls import path

from config.views import home

urlpatterns = [
    path("", home, name="home"),
    path("admin/", admin.site.urls),
]
