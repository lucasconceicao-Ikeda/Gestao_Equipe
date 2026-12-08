# T1: Login e perfis (passo a passo)

Referências: `SPEC.md` (RN-12 e seção 4), `AGENTS.md`, `docs/TAREFAS_FASE1.md`, `docs/TELAS.md`.
Pré-requisito: **T0 concluída e integrada na `main`** (esqueleto, layout base, `seed_demo` e README).
Estimativa: de um a dois dias, em dois Pull Requests.

> Conferido contra o `SPEC.md` (v0.1) e o `TELAS.md` atuais da equipe. Os pontos marcados com **[CONFERIR]** ainda dependem de uma decisão ou de uma verificação.

## Objetivo

Permitir entrar no sistema com usuário e senha e separar **ADM** de **Funcionário**, com tudo protegido **no servidor**. Ao final da T1, ninguém acessa nenhuma página sem login, só o ADM acessa a área de cadastros, e quem recebeu senha do ADM é obrigado a trocá-la no primeiro acesso.

## O que entra e o que não entra

**Entra**
- Tela de login, logout e proteção global das páginas
- Campo de perfil (ADM ou Funcionário) no usuário
- Bloqueio de páginas exclusivas do ADM, com tela de "acesso negado"
- Cabeçalho final: nome do usuário (com "· ADM" para o ADM) e botão **Sair**; menu "Cadastros (ADM)" só para ADM
- Troca obrigatória de senha no primeiro acesso
- Função de serviço para definir senha temporária (usada pela T2)

**Não entra (é de outras tarefas)**
- Tela do ADM para cadastrar funcionários e redefinir senha: **T2**. A T1 entrega só a função que a T2 vai chamar. O `TELAS.md` confirma essa divisão: "redefinir senha" faz parte da aba Funcionários dos Cadastros, que é da T2. O documento de passagem da T0 listava a redefinição na T1; vale corrigi-lo para não gerar dúvida.
- Arquivar funcionário e impedir arquivar o último ADM: **T2**
- Tempo de sessão configurável pelo ADM: **T4**
- SSO com Windows: futuro
- Bloqueio por excesso de tentativas de senha: fora do escopo da v1

## Decisões de projeto desta tarefa

1. **Perfil como campo próprio.** `User.role`, com os valores ADM e Funcionário (padrão: Funcionário). Os campos do Django `is_staff` e `is_superuser` continuam existindo, mas servem **só para o painel `/admin/` do Django**. As regras do sistema usam `role`. Nome do campo em inglês, conforme a proposta da decisão 5 do `SPEC.md`, que ainda está em aberto. Se a equipe escolher português, troque o nome do campo.
2. **Superusuário vira ADM automaticamente.** O comando `createsuperuser` não conhece o campo `role`. Sem tratamento, o primeiro superusuário nasceria como Funcionário e ficaria sem acesso aos cadastros. A solução é um gerenciador de usuários próprio, cujo `create_superuser` define `role = ADM`.
3. **Proteção global por padrão.** Em vez de lembrar de proteger cada página, o Django 5.1+ tem o `LoginRequiredMiddleware`: todas as páginas exigem login, e só as marcadas como públicas (a tela de login) ficam livres. Assim, páginas novas das próximas tarefas já nascem protegidas.
4. **Acesso negado = erro 403**, com uma tela amigável, e não redirecionamento silencioso.
5. **Logout só por POST.** Desde o Django 5.0, o logout não funciona por link simples: o botão **Sair** é um pequeno formulário com `{% csrf_token %}`.
6. **Troca obrigatória por middleware.** Um campo `must_change_password` marca quem precisa trocar; um middleware leva essa pessoa à tela de troca antes de qualquer outra página.
7. **Duas migrações pequenas e revisadas separadamente:** `0002` (perfil) no PR 1 e `0003` (troca de senha) no PR 2. Migrações exigem revisão explícita (`AGENTS.md`).

## Divisão em dois Pull Requests

| PR | Ramo | Conteúdo |
|---|---|---|
| **T1.1** | `t1-login-perfis` | Perfil, migração `0002`, login/logout, proteção global, bloqueio ADM, página de acesso negado, cabeçalho e menu |
| **T1.2** | `t1-troca-senha` | Campo `must_change_password`, migração `0003`, tela e middleware de troca, função de senha temporária |

O T1.2 parte da `main` **depois** do T1.1 integrado.

---

## PR T1.1: perfil, login e proteção

### Passo 1. Modelo e migração
- Em `accounts/models.py`, acrescente ao `User` o campo `role` (escolhas ADM e Funcionário, padrão Funcionário) e uma propriedade `is_adm`.
- Crie o gerenciador de usuários (herdando de `UserManager`) cujo `create_superuser` define `role = ADM` por padrão.
- Gere a migração `0002`. Como já existem usuários em bancos de teste, inclua nela uma **migração de dados** que marque como ADM os usuários com `is_superuser = True`.
- **Revisão explícita:** esta migração altera uma tabela existente.

### Passo 2. Proteção global e configurações
- Em `config/settings.py`: `LOGIN_URL = "login"`, `LOGIN_REDIRECT_URL = "home"`, `LOGOUT_REDIRECT_URL = "login"`.
- Adicione `django.contrib.auth.middleware.LoginRequiredMiddleware` logo depois do `AuthenticationMiddleware`.
- Teste que o `/admin/` continua abrindo e aceitando o login do superusuário **[CONFERIR]**. Se o middleware atrapalhar o admin, a solução é isentá-lo, e não desligar a proteção global.

### Passo 3. Login e logout
- Em `accounts`, rotas `login/` e `logout/` usando as views prontas do Django (`LoginView` e `LogoutView`).
- Tela de login em `templates/accounts/login.html`, estendendo `base.html`, no padrão visual dos mockups: cartão branco centralizado, campos Usuário e Senha, botão principal azul. A tela **não** tem link de cadastro (RN-12: não existe auto-cadastro).
- A view de login precisa estar isenta da proteção global (decorador `login_not_required`).
- Mensagem de erro genérica ("Usuário ou senha incorretos"), sem dizer qual dos dois está errado.
- O `TELAS.md` não traz mockup para login, troca de senha nem "acesso negado". Siga o padrão visual das outras telas, não invente campos além dos descritos neste guia e registre no PR o que foi decidido.

### Passo 4. Permissão de ADM
- Em `accounts/permissions.py`, crie um decorador `adm_required` e um mixin equivalente para views baseadas em classe. Quem não é ADM recebe erro 403 (`PermissionDenied`).
- Crie `templates/403.html`, estendendo `base.html`, com "Acesso negado" e um link para a página inicial.
- Em `registry`, crie uma página provisória `cadastros/` protegida por `adm_required` ("Cadastros: em construção"). Ela serve de alvo para o menu e para os testes. A T2 a substitui.

### Passo 5. Cabeçalho e menu (`templates/base.html`)
- Usuário **não logado**: o cabeçalho mostra só o nome do sistema, sem menu.
- Usuário logado: menu completo, nome do usuário (nome completo ou, se vazio, o login) seguido de " · ADM" para o ADM, e o botão **Sair** (formulário com POST e CSRF).
- O item **Cadastros (ADM)** só aparece para ADM e aponta para a página provisória.
- Ajuste o teste de fumaça `config/test_home.py` da T0: como a página inicial passa a exigir login, o teste precisa criar um usuário e entrar antes de verificar o layout.

### Passo 6. Atualizar o `seed_demo`
- O comando deve passar a definir `role` (ADM para `adm.demo` e Funcionário para os demais) e remover o comentário "atualizar na T1".
- Os usuários de exemplo **não** devem ser obrigados a trocar a senha, para facilitar o desenvolvimento.
- Atualize os testes do comando.

### Passo 7. Testes (arquivos novos: `accounts/test_login.py`, `accounts/test_permissions.py`)
Cada teste cita a regra no nome ou na descrição. Lista mínima:
- Anônimo em `/` é redirecionado para o login
- Login com dados corretos entra e leva à página inicial; com dados errados mostra erro e não entra
- Logout por POST encerra a sessão; por GET não encerra
- Funcionário em `/cadastros/` recebe 403; ADM recebe 200; anônimo é redirecionado
- Menu: o link "Cadastros (ADM)" aparece para ADM e **não** aparece para Funcionário
- `create_superuser` cria usuário com perfil ADM
- A senha fica guardada com hash (o valor gravado não é igual à senha digitada)
- A sessão após o login tem duração de 8 horas (`get_expiry_age() == 28800`)
- Não existe rota de auto-cadastro

---

## PR T1.2: troca obrigatória de senha

### Passo 8. Campo e migração
- Acrescente `must_change_password` (verdadeiro/falso, padrão falso) ao `User`. Gere a migração `0003`.
- **Revisão explícita.**

### Passo 9. Função de senha temporária
- Em `accounts/services.py`, crie `set_temporary_password(user, password)`: define a senha (com hash) e marca `must_change_password = True`. A T2 chama essa função ao criar funcionários e redefinir senhas. Regras de negócio ficam aqui, e não nas views.

### Passo 10. Tela e middleware de troca
- Tela de troca de senha usando a `PasswordChangeView` do Django, estendida para **desligar o marcador** quando a troca der certo. Exige a senha atual e aplica os validadores já configurados no projeto.
- Crie um middleware (depois do `LoginRequiredMiddleware`) que, para usuário logado com `must_change_password = True`, redireciona qualquer página para a tela de troca. Ficam isentos: a própria tela de troca, o logout e os arquivos estáticos.
- Depois da troca, a pessoa segue para a página inicial e a sessão continua ativa.

### Passo 11. Testes (arquivo novo: `accounts/test_password_change.py`)
- Usuário com `must_change_password` é redirecionado para a troca ao abrir qualquer página
- Logout continua funcionando para ele
- Troca com senha atual errada ou senha nova fraca é recusada e o marcador continua ligado
- Troca válida desliga o marcador e libera o acesso
- `set_temporary_password` guarda a senha com hash e liga o marcador
- Usuário sem o marcador não é redirecionado

---

## Prompts prontos para a LLM

Use com `SPEC.md`, `AGENTS.md`, `docs/TELAS.md` e este guia disponíveis. Revise cada resultado antes de seguir.

**Prompt PR T1.1**
```
Leia SPEC.md (RN-12 e seção 4), AGENTS.md, docs/TELAS.md e docs/T1_LOGIN_PERFIS.md.
Trabalhe num ramo novo a partir da main atualizada: t1-login-perfis.
Siga os passos 1 a 7 do guia (PR T1.1).

Resumo: campo User.role (ADM/Funcionário, padrão Funcionário) + propriedade is_adm;
gerenciador cujo create_superuser define role ADM; migração 0002 com migração de
dados que marca como ADM os is_superuser; LoginRequiredMiddleware do Django;
LOGIN_URL/LOGIN_REDIRECT_URL/LOGOUT_REDIRECT_URL; login e logout (logout por POST)
com tela de login no padrão dos mockups e sem link de cadastro; decorador e mixin
adm_required (403); templates/403.html; página provisória cadastros/ em registry
protegida; cabeçalho final no base.html (nome + " · ADM" + botão Sair em formulário
POST; menu "Cadastros (ADM)" só para ADM; sem menu para anônimo); atualização do
config/test_home.py (agora exige login) e do seed_demo (usar role, sem troca
obrigatória) com seus testes; testes novos em accounts/test_login.py e
accounts/test_permissions.py, citando as regras.

Regras: não adicione dependências; não crie o campo must_change_password nem
troca de senha (é o PR T1.2); não crie telas de cadastro de funcionários (T2);
regras de negócio em funções/serviços, não em views ou templates; confirme que
/admin/ continua abrindo e aceitando o login do superusuário. Ao final, liste os
arquivos criados e modificados, explique a migração 0002 e confirme que
python manage.py check, makemigrations --check e test passam.
```

**Prompt PR T1.2** (rodar só depois do T1.1 integrado)
```
Leia SPEC.md (RN-12), AGENTS.md e docs/T1_LOGIN_PERFIS.md. Trabalhe num ramo novo
a partir da main atualizada: t1-troca-senha. Siga os passos 8 a 11 do guia (PR T1.2).

Resumo: campo User.must_change_password (padrão falso) com migração 0003;
accounts/services.py com set_temporary_password(user, password); tela de troca de
senha baseada na PasswordChangeView que desliga o marcador após sucesso; middleware
que redireciona usuários com o marcador para a tela de troca (isentos: a própria
tela, o logout e os estáticos); testes em accounts/test_password_change.py.

Regras: não adicione dependências; não crie telas de cadastro de funcionários nem
botão de redefinir senha (T2); regras em serviços. Ao final, liste os arquivos,
explique a migração 0003 e confirme que check, makemigrations --check e test passam.
```

## Critérios de aceite

- [ ] Usuário sem login é redirecionado para a tela de login em **qualquer** página (exceto o próprio login)
- [ ] Login e logout funcionam; o logout é por POST
- [ ] Funcionário que digita a URL `/cadastros/` recebe "Acesso negado" (403); ADM entra
- [ ] O menu "Cadastros (ADM)" só aparece para ADM, e o cabeçalho mostra "· ADM" e o botão Sair
- [ ] Superusuário criado com `createsuperuser` já entra como ADM
- [ ] Senhas guardadas com hash; não existe auto-cadastro
- [ ] Usuário com senha temporária é obrigado a trocá-la antes de usar o sistema
- [ ] O painel `/admin/` do Django continua funcionando
- [ ] `check`, `makemigrations --check` e `test` passam; migrações `0002` e `0003` revisadas por outra pessoa
- [ ] `SPEC.md` atualizado se alguma regra mudou

## Armadilhas comuns

- **Superusuário sem perfil:** sem o gerenciador próprio, quem roda `createsuperuser` vira Funcionário e perde acesso aos cadastros.
- **Teste de fumaça antigo quebra:** o `config/test_home.py` da T0 espera a página inicial aberta para anônimo. Depois do login obrigatório, ele precisa entrar antes. É uma consequência esperada, não um defeito.
- **Logout por link:** o Django 5 rejeita logout por GET (erro 405). O botão Sair precisa ser formulário POST.
- **Esconder o link não é proteger:** a regra vale no servidor. Teste sempre digitando a URL como Funcionário.
- **Redirecionamento infinito:** o middleware de troca de senha não pode redirecionar a própria tela de troca, o logout nem os estáticos.
- **Usuários arquivados:** na T2, arquivar vai usar `is_active = False`, e o Django já impede esses usuários de entrar. Não crie outro mecanismo.
- **LLM "ajudando demais":** costuma criar tela de cadastro de usuário ou recuperação de senha por e-mail. As duas estão fora do escopo (RN-12: o ADM redefine; sem e-mail).

## Entrega

Cada PR deve trazer: o que foi criado, como testar, as regras tocadas (RN-12 e a seção 4 do `SPEC.md`), a explicação da migração para o revisor e o que ficou pendente. No PR T1.2, acrescente ao `TELAS.md` (seção "Telas ainda sem mockup") uma descrição curta das telas de login, troca de senha e acesso negado como foram feitas. Quando os dois PRs estiverem integrados, T2, T3 e T4 podem começar em paralelo.
