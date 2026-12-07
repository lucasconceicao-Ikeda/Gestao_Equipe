# Testes deste app entram junto com as regras de negócio (SPEC.md, RN-xx).

from django.conf import settings
from django.test import TestCase


class SessionConfigurationTests(TestCase):
    def test_rn12_session_expires_after_eight_hours(self):
        """RN-12: a sessão deve ter duração padrão de oito horas."""
        self.assertEqual(settings.SESSION_COOKIE_AGE, 8 * 60 * 60)

    def test_rn12_session_is_renewed_on_each_request(self):
        """RN-12: a sessão deve ser salva novamente a cada requisição."""
        self.assertTrue(settings.SESSION_SAVE_EVERY_REQUEST)

        # Cria uma sessão para que o Django tenha um cookie a renovar.
        session = self.client.session
        session["rn12_test"] = "session"
        session.save()

        # O login do admin utiliza a sessão e permite testar o middleware.
        first_response = self.client.get("/admin/login/")
        second_response = self.client.get("/admin/login/")

        cookie_name = settings.SESSION_COOKIE_NAME

        self.assertIn(cookie_name, first_response.cookies)
        self.assertIn(cookie_name, second_response.cookies)
        self.assertEqual(
            second_response.cookies[cookie_name]["max-age"],
            settings.SESSION_COOKIE_AGE,
        )
