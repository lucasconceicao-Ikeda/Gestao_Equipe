from io import StringIO

from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase, override_settings

from accounts.models import User


@override_settings(DEBUG=True)
class SeedDemoCommandTests(TestCase):
    def test_seed_demo_cria_um_adm_e_quatro_funcionarios(self):
        call_command("seed_demo", stdout=StringIO())

        self.assertEqual(User.objects.count(), 5)

        adm = User.objects.get(username="adm.demo")
        self.assertTrue(adm.is_staff)
        self.assertTrue(adm.is_superuser)
        self.assertTrue(adm.check_password("Demo@12345"))

        for username in ("ana.demo", "bruno.demo", "carla.demo", "diego.demo"):
            with self.subTest(username=username):
                funcionario = User.objects.get(username=username)
                self.assertFalse(funcionario.is_staff)
                self.assertFalse(funcionario.is_superuser)
                self.assertTrue(funcionario.check_password("Demo@12345"))

    def test_seed_demo_rodado_duas_vezes_nao_duplica_usuarios(self):
        call_command("seed_demo", stdout=StringIO())
        call_command("seed_demo", stdout=StringIO())

        self.assertEqual(User.objects.count(), 5)

    @override_settings(DEBUG=False)
    def test_seed_demo_com_debug_desligado_recusa_sem_criar_usuarios(self):
        with self.assertRaisesMessage(
            CommandError, "seed_demo só roda com DJANGO_DEBUG=1"
        ):
            call_command("seed_demo", stdout=StringIO())

        self.assertEqual(User.objects.count(), 0)

    def test_seed_demo_nao_redefine_senha_existente_sem_opcao(self):
        usuario = User.objects.create_user(
            username="ana.demo",
            first_name="Ana",
            last_name="Silva",
            password="SenhaOriginal!23",
        )

        call_command("seed_demo", stdout=StringIO())

        usuario.refresh_from_db()
        self.assertTrue(usuario.check_password("SenhaOriginal!23"))
        self.assertFalse(usuario.check_password("Demo@12345"))
        self.assertEqual(User.objects.count(), 5)

    def test_seed_demo_redefine_senha_existente_quando_solicitado(self):
        usuario = User.objects.create_user(
            username="ana.demo",
            password="SenhaOriginal!23",
        )

        call_command("seed_demo", "--redefinir-senhas", stdout=StringIO())

        usuario.refresh_from_db()
        self.assertTrue(usuario.check_password("Demo@12345"))
