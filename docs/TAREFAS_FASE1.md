# Fase 1: Fundação (tarefas)

Referências: `SPEC.md` (regras RN-xx e modelo de dados) e `AGENTS.md` (convenções). Cada tarefa vira um ramo e um pull request pequeno, revisado por outra pessoa.

## Ordem e paralelismo

```
T0 Esqueleto (1 pessoa, antes de tudo)
 └─ T1 Login e perfis
     ├─ T2 Funcionários
     ├─ T3 Áreas prioritárias e projetos
     └─ T4 Tipos de atividade e configurações
T5 Instalação de teste no servidor Windows (pode começar após T1)
```

T2, T3 e T4 podem ser feitas em paralelo, por pessoas diferentes, depois que T1 estiver integrada. Como todas mexem em tabelas, **combinem a ordem das migrações** antes de começar.

## Definição de pronto (vale para todas)

- Critérios de aceite atendidos e testes automáticos passando
- Regras tocadas (RN-xx) com teste citando o código
- Permissões verificadas no servidor, com teste de acesso negado
- PR com descrição, instruções de teste e revisão aprovada
- `SPEC.md` atualizado se alguma regra mudou

---

## T0. Esqueleto do projeto

**Objetivo:** base comum para todos trabalharem sem conflito.

**Escopo**
- Projeto Django com apps vazios (`accounts`, `registry`, `timesheet`, `planning`, `dashboard`, `operations`)
- `requirements.txt` com versões fixas, `.gitignore`, `.env.example`
- Layout base das páginas (cabeçalho com Lançamentos, Dashboard, Cadastros) conforme os mockups
- Configuração de testes e de formatador/linter
- Modelo de usuário personalizado (`accounts.User`) definido antes da primeira migração
- Comando `seed_demo` que cria dados fictícios (um ADM e alguns funcionários); as tarefas seguintes ampliam o comando com os dados do próprio módulo
- `README` com os passos para rodar
- Passo a passo detalhado e prompts prontos em `docs/T0_ESQUELETO.md`

**Critérios de aceite**
- Uma pessoa nova clona o repositório e roda o sistema e os testes seguindo só o `README`
- `python manage.py test` passa (mesmo com poucos testes)

---

## T1. Login e perfis

**Objetivo:** entrar no sistema com usuário e senha e separar ADM de Funcionário (RN-12).

**Escopo**
- Login e logout com o sistema nativo do Django
- Perfil ADM e Funcionário
- Primeiro acesso: troca de senha obrigatória
- Sessão expira após inatividade (padrão 8 h, configurável)
- Proteção reutilizável para views exclusivas do ADM
- Menu "Cadastros (ADM)" visível só para ADM

**Critérios de aceite**
- Usuário sem login é redirecionado para a tela de login em qualquer página
- Funcionário que acessa a URL de um cadastro recebe "acesso negado" (não apenas botão escondido)
- Senha é guardada com hash; após reset pelo ADM, a troca no próximo login é obrigatória
- Não existe tela de auto-cadastro

**Testes:** acesso sem login, acesso negado para Funcionário, troca obrigatória de senha, expiração de sessão.

---

## T2. Cadastro de funcionários

**Objetivo:** o ADM gerencia as pessoas (RN-09, RN-12).

**Escopo**
- Lista, criação, edição, arquivar/restaurar
- Campos: nome, usuário (igual ao login do Windows), perfil, senha inicial
- Redefinir senha de um funcionário
- Opção "Mostrar arquivados"

**Critérios de aceite**
- Só ADM acessa
- Usuário (login) é único
- Funcionário arquivado não consegue entrar e some das listas de escolha, mas o histórico fica
- Não é possível arquivar o último ADM ativo

**Testes:** permissões, unicidade do usuário, bloqueio de login do arquivado, bloqueio de arquivar o último ADM.

---

## T3. Áreas prioritárias e projetos

**Objetivo:** cadastrar o que o funcionário vai escolher ao lançar (RN-09, RN-10, RN-11).

**Escopo**
- Áreas prioritárias: lista, criação, edição, ordem de prioridade, arquivar/restaurar
- Projetos: lista com busca e filtro de arquivados; criação, edição, arquivar/restaurar
- Campos do projeto: nome, descrição, área prioritária, início, data de entrega, status
- Conforme o mockup de Cadastros (lista + formulário)

**Critérios de aceite**
- Só ADM acessa
- Não existe campo de responsável no projeto
- Data de entrega não pode ser anterior ao início
- Projeto/área arquivados saem das listas de escolha e continuam no histórico
- Não é possível arquivar uma área que tem projetos ativos sem avisar o ADM (decidir o comportamento na revisão)

**Testes:** permissões, validação de datas, arquivamento, filtro de arquivados.

**Dependência:** decisão **[PENDENTE-1]** (área na entrega) não bloqueia esta tarefa.

---

## T4. Tipos de atividade e configurações

**Objetivo:** definir as atividades que o funcionário escolhe e o expediente usado no cálculo (RN-02, RN-04).

**Escopo**
- Tipos de atividade: lista, criação, edição, arquivar/restaurar
- Configurações: `expediente_horas` (padrão 9) e tempo de sessão
- Leitura da configuração disponível para o restante do sistema por uma função única

**Critérios de aceite**
- Só ADM acessa
- Nome do tipo de atividade é único entre os não arquivados
- Alterar o expediente muda o valor lido pelo sistema, sem reiniciar
- Expediente só aceita valor numérico positivo

**Testes:** permissões, unicidade, validação do expediente, leitura da configuração.

---

## T5. Instalação de teste no servidor Windows

**Objetivo:** descobrir cedo os problemas de rede, firewall e Windows.

**Escopo**
- Rodar o sistema como serviço do Windows, subindo sozinho com o servidor
- Acesso por nome de host a partir de outras máquinas da rede (liberar a porta no firewall)
- Backup básico: cópia diária do arquivo do banco para outro local, com registro de data
- Documento `docs/INSTALACAO_WINDOWS.md` com o passo a passo

**Critérios de aceite**
- Outra máquina da rede abre o sistema pelo navegador usando o nome do servidor
- Reiniciar o servidor reinicia o sistema sem intervenção
- Backup gerado automaticamente e **restaurado com sucesso em um teste**, seguindo apenas o documento

**Dependência:** T1 integrada; combinar IP fixo, nome de host e porta com a TI.

---

## Para decidir antes de começar

1. Pendências **[PENDENTE-5]** (idioma do código) e **[PENDENTE-6]** (hospedagem do Git) do `SPEC.md`
2. Quem faz a T0 e quem revisa os PRs de cada tarefa
3. Ferramenta de LLM de cada pessoa e o nome do arquivo de contexto que ela lê (`AGENTS.md`, `CLAUDE.md` etc.)
