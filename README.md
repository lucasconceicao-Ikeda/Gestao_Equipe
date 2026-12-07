# Gestão de Equipe

Sistema web interno para registrar em quais projetos a equipe atuou em cada dia e oferecer ao gestor uma visão geral por meio de um dashboard. O projeto usa Python, Django e SQLite na primeira versão. Não é um sistema de ponto nem de controle de jornada; consulte a [SPEC.md](SPEC.md) para as regras e o escopo completos.

## Requisitos

- Windows 10 ou 11.
- Git instalado e disponível no PowerShell.
- Python 3.10 ou superior instalado e disponível pelo comando `py` (ou `python`).
- Acesso a este repositório no GitHub.

## Instalação do zero (Windows / PowerShell)

Execute os comandos abaixo no PowerShell, na ordem indicada.

### 1. Clonar o repositório

```powershell
git clone https://github.com/lucasconceicao-Ikeda/Gestao_Equipe.git
cd Gestao_Equipe
```

### 2. Criar e ativar o ambiente virtual

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Se o PowerShell bloquear a execução do script de ativação, libere scripts locais para o usuário atual e tente ativar novamente:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
.\.venv\Scripts\Activate.ps1
```

Quando estiver ativo, o terminal normalmente mostrará `(.venv)` no início da linha.

### 3. Instalar as dependências

Com o ambiente virtual ativado:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configurar as variáveis de ambiente

Copie o arquivo de exemplo:

```powershell
Copy-Item .env.example .env
notepad .env
```

No arquivo `.env`, gere uma chave secreta executando no PowerShell:

```powershell
python -c "from django.core.management.utils import get_random_secret_key as k; print(k())"
```

Copie o valor gerado para `DJANGO_SECRET_KEY`. Em desenvolvimento local, configure também:

```dotenv
DJANGO_DEBUG=1
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
```

Mantenha `DJANGO_DB_PATH` vazio para usar o banco SQLite padrão `db.sqlite3` na raiz do projeto. O arquivo `.env` contém configurações locais e não deve ser enviado ao Git. **Não use `DJANGO_DEBUG=1` em produção.**

### 5. Criar as tabelas do banco

```powershell
python manage.py migrate
```

### 6. Criar os usuários fictícios de demonstração

```powershell
python manage.py seed_demo
```

O comando só funciona com `DJANGO_DEBUG=1`. Ele cria as contas fictícias abaixo e pode ser executado novamente sem duplicá-las:

| Usuário | Nome | Perfil técnico |
|---|---|---|
| `adm.demo` | Administrador Demonstração | ADM (staff e superusuário) |
| `ana.demo` | Ana Silva | Funcionário |
| `bruno.demo` | Bruno Santos | Funcionário |
| `carla.demo` | Carla Oliveira | Funcionário |
| `diego.demo` | Diego Costa | Funcionário |

A senha fictícia padrão das contas criadas é **`Demo@12345`**. Ela pode ser alterada ao criar as contas com `python manage.py seed_demo --senha "OutraSenhaFicticia"`. Para redefinir também as senhas das contas que já existem, acrescente `--redefinir-senhas`. Sem essa opção, o comando preserva as senhas existentes. Essas credenciais são apenas para desenvolvimento e demonstração; nunca use senhas reais nem as reutilize em produção.

### 7. Iniciar o servidor de desenvolvimento

```powershell
python manage.py runserver
```

Abra http://127.0.0.1:8000/ no navegador. O comando `runserver` é destinado ao desenvolvimento local, não à operação em produção.

### 8. Executar os testes

Em outro terminal PowerShell, entre na pasta do projeto, ative o ambiente virtual e execute:

```powershell
.\.venv\Scripts\Activate.ps1
python manage.py test
```

## Estrutura de pastas

- `accounts/`: usuários e funcionalidades relacionadas às contas e autenticação.
- `config/`: configurações gerais do Django, URLs e pontos de entrada WSGI/ASGI.
- `dashboard/`: módulo do painel de visualização da equipe.
- `docs/`: especificação, tarefas, instruções e referências das telas.
- `operations/`: operações administrativas, como backup e auditoria.
- `planning/`: planejamento, metas e entregas.
- `registry/`: cadastros de projetos, áreas prioritárias, tipos de atividade e configurações.
- `static/`: arquivos estáticos próprios, como CSS e JavaScript.
- `templates/`: modelos HTML compartilhados pelas páginas.
- `timesheet/`: lançamentos diários de atividades e ausências.
- `.venv/`: ambiente virtual local do Python (criado por cada pessoa; não é versionado).

Na raiz também ficam `manage.py` (comandos do Django), `requirements.txt` (dependências), `.env.example` (modelo de configuração), `SPEC.md` (fonte da verdade das regras) e `AGENTS.md` (convenções para desenvolvimento).

## Problemas comuns

### O ambiente virtual não está ativado

Se o comando `python` não encontrar o Django, confirme que o PowerShell está na pasta do projeto e ative o ambiente:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Confira se `(.venv)` aparece no início do terminal.

### DJANGO_SECRET_KEY ausente

Se o Django informar que `DJANGO_SECRET_KEY` não foi definida, confira se o arquivo `.env` existe na raiz, se foi copiado de `.env.example` e se `DJANGO_SECRET_KEY` contém o valor gerado pelo comando da etapa 4. Salve o arquivo e execute o comando novamente.

### Banco sem tabelas

Se aparecer erro indicando tabela inexistente, execute as migrações com o ambiente virtual ativado:

```powershell
python manage.py migrate
python manage.py seed_demo
```

O banco SQLite é local e ignorado pelo Git; cada instalação precisa executar `migrate` antes de usar o sistema.

## Documentação para desenvolvimento

Leia [AGENTS.md](AGENTS.md) antes de alterar código. As regras de negócio estão em [SPEC.md](SPEC.md), e o planejamento da primeira fase está em [docs/TAREFAS_FASE1.md](docs/TAREFAS_FASE1.md).
