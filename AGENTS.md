# AGENTS.md: contexto para assistentes de código (LLMs)

Leia este arquivo e o `SPEC.md` antes de gerar ou alterar código. Em caso de conflito, o `SPEC.md` vence. Se uma tarefa exigir contrariar o `SPEC.md`, pare e avise a pessoa em vez de decidir sozinho.

## O que é o projeto

Sistema web interno de gestão de equipe (15 a 25 usuários), hospedado em servidor Windows na rede local. Funcionários lançam em quais projetos atuaram a cada dia; o gestor (ADM) administra cadastros; um dashboard somente leitura mostra a visão geral. Detalhes em `SPEC.md`.

## Stack

- Python + Django (fixar versões em `requirements.txt`)
- SQLite na v1 (não usar recursos exclusivos de PostgreSQL)
- Templates Django + JavaScript simples no navegador; gráficos com biblioteca JS (Chart.js/Plotly e uma lib de Gantt), sem framework de frontend pesado
- Sem dependências que precisem de internet em produção (rede interna)

## Comandos

Execute no PowerShell, a partir da raiz do repositório. Primeiro crie e ative o ambiente virtual; instale as dependências nele:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Preencha DJANGO_SECRET_KEY e use DJANGO_DEBUG=1 somente no desenvolvimento.
python -c "from django.core.management.utils import get_random_secret_key as k; print(k())"
python manage.py check
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
python manage.py test
```

Se a ativação for bloqueada pelo PowerShell, execute `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` e tente novamente. O comando `seed_demo` só funciona com `DJANGO_DEBUG=1`; a senha fictícia padrão é `Demo@12345`, e pode ser alterada com `--senha`. Use `--redefinir-senhas` somente quando também quiser trocar as senhas das contas de demonstração já existentes.

Antes de abrir um PR: execute `python manage.py test`; quando o linter/formatador do projeto estiver configurado, execute também a verificação de qualidade correspondente.

## Estrutura

Apps Django separados por módulo: `accounts` (login, perfis), `registry` (projetos, áreas, atividades, configurações), `timesheet` (lançamentos e ausências), `planning` (metas e entregas), `dashboard` e `operations` (backup, auditoria). Regras de negócio ficam em funções/serviços testáveis, **não** dentro de views ou templates.

## Regras que NUNCA devem ser quebradas

1. **Lançamento não guarda horas nem fração.** A divisão do dia (1 ÷ N lançamentos) e as horas são calculadas na consulta (RN-02).
2. **Nunca excluir** projeto, funcionário, tipo de atividade ou área prioritária que tenha histórico: **arquivar** (RN-09).
3. **Permissões no servidor.** Toda view de cadastro, de férias e de edição de dados de terceiros exige perfil ADM, verificado no backend. Funcionário só altera os próprios registros.
4. Itens arquivados não aparecem nas listas de escolha, mas continuam aparecendo no histórico e nos gráficos.
5. Em dia de falta, abono ou férias não se lança atividade (RN-07).
6. Toda alteração de dados de negócio grava histórico (quem, quando, antes e depois).
7. O dashboard é somente leitura para todos.
8. Senhas sempre com o hash do Django. Nunca em texto puro, nunca em log.

## Convenções

- Código, nomes de modelos e campos do banco em **inglês** (pendente de confirmação, ver `SPEC.md` seção 9, item 5); textos da interface e documentação em **português (Brasil)**.
- Datas em formato dd/mm/aaaa na interface; fuso horário de Brasília.
- Mudanças em modelos geram migração própria, em PR próprio ou claramente separada, e **passam por revisão explícita**.
- Funções pequenas, com nomes claros. Sem comentários que apenas repetem o código; comentar o porquê de regras de negócio, citando o código da regra (ex.: `# RN-02`).
- Não adicionar dependências sem avisar e justificar no PR.

## Testes

- Cada regra de negócio do `SPEC.md` (RN-xx) deve ter pelo menos um teste citando o código da regra no nome ou na descrição.
- Escrever o teste da regra antes ou junto da implementação.
- Testes não podem depender de dados reais nem de internet.

## Segurança e privacidade

- Nunca incluir senhas, chaves, dados reais de funcionários ou caminhos/configurações do servidor no código, nos prompts ou nos testes. Usar dados fictícios.
- Segredos ficam em variáveis de ambiente ou em arquivo fora do repositório (`.env` no `.gitignore`).
- Seguir as proteções padrão do Django (CSRF, escape de templates, `DEBUG = False` em produção).

## Como trabalhar numa tarefa

1. Ler a tarefa (`docs/TAREFAS_FASE1.md` ou o item do repositório), o `SPEC.md` e os arquivos relacionados.
2. Se algo estiver ambíguo ou em **[PENDENTE]**, perguntar antes de implementar.
3. Fazer a menor mudança que cumpre os critérios de aceite. Não refatorar o que não foi pedido.
4. Rodar os testes. Descrever no PR o que mudou, como testar e quais regras (RN-xx) foram tocadas.
