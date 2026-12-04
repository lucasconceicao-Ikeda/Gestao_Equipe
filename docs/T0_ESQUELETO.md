# T0: Esqueleto do projeto (passo a passo)

Referências: `SPEC.md`, `AGENTS.md`, `TAREFAS_FASE1.md`.
Quem faz: **uma pessoa**, antes de qualquer outra tarefa. Todos dependem dela.
Estimativa: de meio dia a um dia, incluindo a revisão.

## Objetivo

Entregar uma base que qualquer pessoa clone, rode e teste em poucos minutos, com a estrutura de pastas, as configurações e as ferramentas já decididas. O esqueleto **não tem regras de negócio**: só infraestrutura. As tabelas de negócio nascem nas tarefas T1 a T4.

## Pré-requisitos

- Git instalado e acesso ao repositório (decisão pendente no `SPEC.md`, item 6)
- Python numa versão suportada pelo Django escolhido
- Django na **versão LTS vigente** (confirmar em djangoproject.com na hora de começar e fixar em `requirements.txt`)
- Windows/PowerShell: se o script de ativação do ambiente virtual for bloqueado, liberar para o usuário atual com `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

## Passo a passo

### 1. Repositório e arquivos de base
- Criar o repositório e adicionar `SPEC.md`, `AGENTS.md` (na raiz) e `docs/TAREFAS_FASE1.md`, `docs/T0_ESQUELETO.md`
- `.gitignore`: `.venv/`, `__pycache__/`, `*.sqlite3`, `.env`, `backups/`, `staticfiles/`
- `.gitattributes` com `* text=auto` para evitar conflitos de fim de linha entre Windows e outros sistemas
- `.env.example` com as variáveis sem valores reais (ver passo 4)

### 2. Ambiente virtual e dependências
- Criar `.venv` e instalar Django
- Gerar `requirements.txt` com **versões fixas** (`pip freeze`). Dependências de desenvolvimento (linter) em `requirements-dev.txt`
- Regra do `AGENTS.md`: nenhuma dependência nova sem avisar e justificar no PR

### 3. Projeto Django e apps vazios
- Projeto de configuração chamado `config`, criado na raiz (`django-admin startproject config .`)
- Apps: `accounts`, `registry`, `timesheet`, `planning`, `dashboard`, `operations` (um `startapp` para cada), todos registrados em `INSTALLED_APPS`

Estrutura esperada:

```
.
├── SPEC.md
├── AGENTS.md
├── README.md
├── manage.py
├── requirements.txt
├── requirements-dev.txt
├── .env.example
├── config/            (settings, urls, wsgi)
├── accounts/          (login, perfis)
├── registry/          (projetos, áreas, atividades, configurações)
├── timesheet/         (lançamentos e ausências)
├── planning/          (metas e entregas)
├── dashboard/
├── operations/        (backup, auditoria)
├── templates/         (base.html e páginas compartilhadas)
├── static/            (css, js, bibliotecas locais)
└── docs/
```

### 4. Configurações (`config/settings.py`)
- `SECRET_KEY`, `DEBUG` e `ALLOWED_HOSTS` lidos de **variáveis de ambiente** (`.env`), nunca fixos no código. Padrão seguro: `DEBUG` desligado
- Idioma `pt-br` e fuso `America/Sao_Paulo`
- Banco SQLite, com o caminho do arquivo configurável por variável de ambiente (facilita o backup e a instalação no servidor)
- Sessão expira após **8 h** de inatividade (`SESSION_COOKIE_AGE` + renovação a cada requisição). Esse valor virará configuração do ADM na T4
- Arquivos estáticos servidos localmente. **Sem CDN**: o sistema roda em rede interna, então bibliotecas de gráficos serão copiadas para `static/` quando chegarmos ao dashboard

### 5. Modelo de usuário personalizado (importante)
O Django recomenda definir o modelo de usuário **antes da primeira migração**, porque trocar depois é muito trabalhoso. Como nosso funcionário é o próprio usuário do sistema:
- Em `accounts`, criar `User` herdando de `AbstractUser`, **sem campos extras ainda**
- `AUTH_USER_MODEL = "accounts.User"`
- Gerar e commitar a migração inicial

O campo de perfil (ADM/Funcionário), o arquivamento e o resto entram na T1 e na T2, por migrações próprias e revisadas.

### 6. Layout base das páginas
- `templates/base.html` com o cabeçalho dos mockups: nome do sistema, menu (Lançamentos, Dashboard, Cadastros) e usuário com "Sair"
- O item "Cadastros (ADM)" ainda aparece para todos aqui. A T1 passa a mostrá-lo só para ADM
- CSS simples e próprio, com as cores e espaçamentos dos mockups, em um arquivo único. Sem framework de frontend
- Uma página inicial provisória, só para provar que o layout carrega

### 7. Ferramentas de qualidade
- Formatador e linter únicos para todos (sugestão: Ruff) com configuração no repositório. Um só comando para formatar e verificar
- Um teste de fumaça: a página inicial responde com sucesso
- `python manage.py test` e o linter passando

### 8. Comando `seed_demo`
- Comando de gerenciamento em `accounts`, que cria dados **fictícios**: um usuário ADM e alguns funcionários de exemplo
- Seguro de repetir (não duplica dados) e **recusa rodar com `DEBUG` desligado**, para nunca encher o servidor de produção com dados de teste
- Senhas de exemplo fictícias, nunca reais
- As tarefas seguintes ampliam o comando com os dados do próprio módulo: projetos, áreas e atividades (T3 e T4), lançamentos (Fase 2)

### 9. README
Conteúdo mínimo: o que é o projeto, requisitos, como criar o ambiente, configurar o `.env`, migrar, popular dados de exemplo, rodar e testar. Deve funcionar seguindo **somente** o texto, em uma máquina Windows limpa.

### 10. Proteções do repositório e entrega
- Abrir o PR da T0 e **pedir revisão de outra pessoa**
- Depois de integrado, configurar o ramo principal como protegido: sem commit direto, PR com revisão obrigatória, testes passando
- Avisar a equipe que as tarefas T1 em diante podem começar

## Prompts prontos para a LLM

Use cada prompt numa conversa com o `SPEC.md` e o `AGENTS.md` anexados ou lidos pela ferramenta. Revise o resultado antes de seguir para o próximo.

**Prompt 1: estrutura**
```
Leia SPEC.md e AGENTS.md. Crie o esqueleto do projeto Django descrito na tarefa
T0, passos 1 a 3: projeto "config" na raiz e os apps accounts, registry,
timesheet, planning, dashboard e operations, registrados em INSTALLED_APPS.
Inclua .gitignore, .gitattributes, .env.example e requirements.txt com versões
fixas. Não crie nenhum modelo de negócio e não adicione dependências além do
Django. Ao final, liste os arquivos criados.
```

**Prompt 2: configurações e usuário**
```
Siga os passos 4 e 5 da T0. Configure settings.py lendo SECRET_KEY, DEBUG e
ALLOWED_HOSTS de variáveis de ambiente (DEBUG desligado por padrão), idioma
pt-br, fuso America/Sao_Paulo, caminho do SQLite configurável por variável,
sessão de 8 horas de inatividade e arquivos estáticos locais, sem CDN. Crie em
accounts o modelo User herdando de AbstractUser, sem campos extras, defina
AUTH_USER_MODEL e gere a migração inicial. Explique cada configuração em uma
linha.
```

**Prompt 3: layout e testes**
```
Siga os passos 6 e 7 da T0. Crie templates/base.html com cabeçalho (nome do
sistema, menu Lançamentos / Dashboard / Cadastros, usuário e Sair) e um CSS
único e simples, com paleta azul, branco e cinza como nos mockups. Crie uma
página inicial provisória e um teste de fumaça que verifique que ela responde
com sucesso. Configure o Ruff e deixe um único comando para formatar e verificar.
```

**Prompt 4: seed e README**
```
Siga os passos 8 e 9 da T0. Crie o comando seed_demo em accounts: cria um ADM e
quatro funcionários fictícios, é idempotente e se recusa a rodar quando DEBUG
estiver desligado. Escreva o README com os passos para rodar o projeto do zero em
Windows e ajuste a seção "Comandos" do AGENTS.md para refletir os comandos reais.
Inclua testes do seed_demo (cria os usuários, não duplica, recusa sem DEBUG).
```

## Critérios de aceite

- [ ] Uma pessoa que nunca viu o projeto clona o repositório e, **só com o README**, roda o sistema e os testes numa máquina Windows
- [ ] `python manage.py test` e o linter passam sem erros
- [ ] A página inicial abre com o layout base (cabeçalho e menu)
- [ ] `seed_demo` cria os usuários de exemplo, pode ser repetido sem duplicar e recusa rodar com `DEBUG` desligado
- [ ] Nenhum segredo, senha real ou arquivo de banco no repositório
- [ ] `AUTH_USER_MODEL` definido e migração inicial commitada
- [ ] Seção "Comandos" do `AGENTS.md` atualizada com os comandos reais
- [ ] PR revisado por outra pessoa e ramo principal protegido

## Armadilhas comuns

- **Banco de dados no Git:** o arquivo SQLite não pode ser versionado. Cada pessoa tem o seu, criado por `migrate` e `seed_demo`.
- **Troca do modelo de usuário depois:** evitada pelo passo 5. Se for esquecida, o retrabalho é grande.
- **Código de LLM que "inventa" configuração:** conferir cada item do `settings.py` contra a documentação do Django. Segredo ou `DEBUG = True` fixo no código é motivo para recusar o PR.
- **Fim de linha no Windows:** sem o `.gitattributes`, arquivos aparecem como alterados sem ter mudado.
- **`runserver` não é produção:** serve só para desenvolvimento. A execução no servidor é tratada na T5.

## Entrega

Ao terminar, deixar no PR: o que foi criado, os comandos para rodar, as decisões que a pessoa tomou por conta própria (versões, ferramenta de lint) e o que ficou pendente. Quem vai pegar a T1 usa esse PR como ponto de partida.
