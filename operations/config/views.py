from django.shortcuts import render


def home(request):
    """Página inicial provisória. Será substituída pela tela de lançamentos."""
    return render(request, "home.html")
