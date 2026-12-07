from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """Usuário do sistema (funcionário ou ADM).

    Sem campos extras por enquanto: perfil e arquivamento entram nas tarefas T1 e T2,
    em migrações próprias. Definido já na T0 porque o Django exige o modelo de usuário
    personalizado antes da primeira migração.
    """
