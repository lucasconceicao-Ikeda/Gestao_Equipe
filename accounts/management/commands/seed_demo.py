"""Cria contas fictícias para desenvolvimento local."""

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from accounts.models import User


SENHA_PADRAO = "Demo@12345"
USUARIOS_DEMO = (
    {
        "username": "adm.demo",
        "first_name": "Administrador",
        "last_name": "Demonstração",
        "is_staff": True,
        "is_superuser": True,
    },
    {
        "username": "ana.demo",
        "first_name": "Ana",
        "last_name": "Silva",
        "is_staff": False,
        "is_superuser": False,
    },
    {
        "username": "bruno.demo",
        "first_name": "Bruno",
        "last_name": "Santos",
        "is_staff": False,
        "is_superuser": False,
    },
    {
        "username": "carla.demo",
        "first_name": "Carla",
        "last_name": "Oliveira",
        "is_staff": False,
        "is_superuser": False,
    },
    {
        "username": "diego.demo",
        "first_name": "Diego",
        "last_name": "Costa",
        "is_staff": False,
        "is_superuser": False,
    },
)


class Command(BaseCommand):
    help = "Cria usuários fictícios para demonstração (somente com DEBUG ativo)."

    def add_arguments(self, parser):
        parser.add_argument(
            "--senha",
            default=SENHA_PADRAO,
            help="Senha fictícia para contas novas (ou para redefinir com a outra opção).",
        )
        parser.add_argument(
            "--redefinir-senhas",
            action="store_true",
            help="Redefine também a senha das contas de demonstração já existentes.",
        )

    def handle(self, *args, **options):
        if not settings.DEBUG:
            raise CommandError("seed_demo só roda com DJANGO_DEBUG=1")

        senha = options["senha"]
        redefinir_senhas = options["redefinir_senhas"]
        criados = 0
        existentes = 0

        for dados in USUARIOS_DEMO:
            usuario, criado = User.objects.get_or_create(
                username=dados["username"],
                defaults={
                    **dados,
                    "is_active": True,
                },
            )

            if criado:
                usuario.set_password(senha)
                usuario.save(update_fields=["password"])
                criados += 1
            else:
                existentes += 1
                if redefinir_senhas:
                    usuario.set_password(senha)
                    usuario.save(update_fields=["password"])

        # TODO(T1): atualizar este comando para preencher o campo de perfil
        # quando ele for criado no modelo User.
        self.stdout.write(
            self.style.SUCCESS(
                f"Usuários criados: {criados}; já existentes: {existentes}."
            )
        )
