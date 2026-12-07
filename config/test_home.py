from django.test import TestCase
from django.urls import reverse


class HomePageTests(TestCase):
    """Teste de fumaça: a página inicial abre com o layout base."""

    def test_home_responde_com_sucesso(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)

    def test_home_usa_layout_base_com_menu(self):
        response = self.client.get(reverse("home"))
        self.assertTemplateUsed(response, "base.html")
        for texto in ("Gestão de Equipe", "Lançamentos", "Dashboard", "Cadastros (ADM)"):
            self.assertContains(response, texto)
