# Telas do sistema (mockups de referência)

Estas são as telas que precisam ser criadas. As imagens ficam em `docs/mockups/` e o desenho original está no artefato citado na seção 3 do `SPEC.md`.

**Como usar:** o layout, os rótulos e a organização dos mockups são a referência visual. As regras de negócio vêm do `SPEC.md` (RN-xx); em caso de conflito entre mockup e `SPEC.md`, vale o `SPEC.md`. Todos os nomes, números e datas dos mockups são **fictícios** e não devem virar texto fixo no sistema.

| Tela | Mockup | Quem acessa | Fase | Tarefa |
|---|---|---|---|---|
| Layout base (cabeçalho e menu) | as três imagens | Todos | 1 | T0 |
| Cadastros > Projetos | `mockups/cadastros-projetos.png` | ADM | 1 | T3 |
| Cadastros > demais abas | sem mockup próprio (seguir o padrão de Projetos) | ADM | 1 | T2, T3, T4 |
| Lançamentos (semana) | `mockups/lancamentos.png` | Todos | 2 | (fase 2) |
| Dashboard | `mockups/dashboard.png` | Todos (leitura) | 4 | (fase 4) |

---

## Convenções gerais

- **Cabeçalho:** nome "Gestão de Equipe" à esquerda, menu **Lançamentos | Dashboard | Cadastros (ADM)** (aba ativa em azul com sublinhado) e, à direita, o nome do usuário e o botão **Sair**. Para o ADM o nome aparece seguido de "· ADM".
- O item **Cadastros (ADM)** só aparece para ADM e a URL é protegida no servidor (T1). Os mockups de funcionário mostram o item apenas por ilustração.
- Interface em português (Brasil), datas em dd/mm/aaaa (nos cartões de dia, formato curto como "Seg, 30/11").
- Cores: cada projeto tem uma cor, e a mesma cor vale no cronograma, nos gráficos e na legenda. Ausências (falta, abono, férias) são sempre cinza.
- Cartões brancos com borda arredondada sobre fundo cinza-claro; botão principal azul.

---

## 1. Lançamentos

![Lançamentos](mockups/lancamentos.png)

**Layout:** formulário "Novo lançamento" na coluna esquerda; cartões por dia na coluna direita.

**Topo da tela**
- Título "Meus lançamentos"
- Navegação de semana: botões `‹` e `›`, intervalo ("30 nov – 4 dez 2026") e botão **Hoje**
- Resumo da semana: "Lançado na semana: 27 h (3 dias)" (dias com atividade × expediente; ausências não entram)

**Formulário "Novo lançamento"**
- Mostra "Dia selecionado: Qui, 03/12" (clicar num cartão de dia seleciona a data)
- Alternador **Atividade | Falta | Abono**
- Campos: Data; Projeto ("Selecione um projeto"); Atividade ("Selecione", lista definida pelo gestor); Observação (opcional)
- Caixa informativa "Tempo calculado automaticamente": mostra o expediente dividido entre as atividades do dia, incluindo o lançamento que está sendo criado (ex.: "o dia passa a ter 4 atividades de 2,25 h cada")
- Texto de apoio: ao adicionar ou remover atividades, o sistema redistribui as horas do dia
- Botão **Salvar lançamento**
- Projeto e Atividade só listam itens não arquivados (RN-04)

**Cartões por dia** (um por dia da semana)
- Título com dia e data ("Seg, 30/11"); o dia atual leva "· hoje" e borda azul de destaque
- Selo à direita: "9 h · dividido em 2", "9 h · 1 atividade", "Falta", "Abono" ou "Férias"
- Linha de atividade: "Projeto A · Desenvolvimento", horas (4,5 h), links **Editar** e **Excluir**
- Falta ou abono: linha "Ausência · Obs.: …" com **Editar** e **Excluir**
- Férias: cartão tracejado e cinza com "Período lançado pelo gestor. Dia bloqueado para atividades." Sem editar nem excluir para o funcionário (RN-06)

**Regras envolvidas:** RN-01, RN-02 (horas calculadas na consulta, nunca gravadas), RN-03, RN-04, RN-05, RN-06, RN-07, RN-08.

**Pontos de atenção**
- O mockup mostra só segunda a sexta. A proposta atual do `SPEC.md` é permitir lançamento em fim de semana, mas a decisão está em aberto ([PENDENTE-4]).
- O mockup só desenha o formulário no modo **Atividade**. Em **Falta** e **Abono** não há projeto nem atividade (RN-05, RN-07), então esses campos e a caixa de cálculo não se aplicam; o formulário fica com Data e Observação.
- Em dia de falta, abono ou férias o sistema não aceita atividade (RN-07). O caso inverso (ausência em dia que já tem atividade) segue em aberto em [PENDENTE-3].

---

## 2. Cadastros > Projetos

![Cadastros: Projetos](mockups/cadastros-projetos.png)

**Layout:** título "Cadastros" com aviso "Acesso restrito a administradores. Itens arquivados saem das listas de escolha, mas o histórico de lançamentos é mantido."; abas **Projetos | Funcionários | Atividades | Áreas prioritárias | Configurações**; formulário na coluna esquerda e lista na direita.

**Formulário "Editar projeto"** (vira "Novo projeto" ao criar)
- Nome; Área prioritária (seleção); Início; Data de entrega; Status; Descrição (opcional)
- Botões **Cancelar** e **Salvar**
- Não existe campo de responsável (RN-10)
- Data de entrega não pode ser anterior ao início (T3)

**Lista**
- Busca "Buscar projeto", link **Mostrar arquivados** e botão **+ Novo projeto**
- Colunas: Projeto | Área prioritária | Entrega | Status (selo) | Ações
- Ações: **Editar** e **Arquivar** (vermelho); projeto arquivado aparece em cinza com **Restaurar**
- A linha em edição fica destacada
- Nota abaixo da lista: "Metas e entregas de cada projeto serão cadastradas na etapa de planejamento."

**Regras envolvidas:** RN-09, RN-10, RN-11.

**Pontos de atenção**
- O mockup mostra os selos Planejado, Em andamento e Arquivado. A lista oficial de status e a relação com o arquivamento estão em aberto em [PENDENTE-9] (proposta: status Planejado, Em andamento e Concluído, com "Arquivado" como indicador separado, conforme RN-09).
- As outras abas (Funcionários, Atividades, Áreas prioritárias, Configurações) não têm mockup. Usar o mesmo padrão: formulário à esquerda, lista à direita, busca, **Mostrar arquivados**, Arquivar/Restaurar.

---

## 3. Dashboard

![Dashboard](mockups/dashboard.png)

**Acesso:** todos, somente leitura.

**Filtros (topo):** Período (mês), Projeto, Funcionário, Tipo de atividade, Área prioritária (cada um com "Todos"/"Todas") e o botão escuro **Modo reunião**.

**Blocos**
1. **Cronograma dos projetos (Gantt):** uma barra por projeto, com nome e área à esquerda, rótulo na barra ("Projeto A · até 30/01"), losango para cada entrega, linha vermelha "Hoje, 03/12" e eixo em meses. Fonte: datas do projeto e prazos das entregas.
2. **Funcionários × dias por projeto:** barras horizontais empilhadas por funcionário, um segmento por projeto com o valor em dias; segmento cinza para ausências ("5 aus."). Unidade: dias de esforço dividido (soma das frações da RN-02).
3. **Visão geral do setor:** alternador **Esforço dividido | Dias com atividade**; gráfico de rosca com o total no centro ("95 dias") e legenda por projeto com valor e percentual ("Projeto A · 44 (46%)").
4. **Próximas entregas:** lista com nome da entrega e projeto, área e data, e um selo "em 43 dias".
5. **Disponibilidade da equipe:** "Hoje, qui 03/12 · 1 de 5 ausente" com a pessoa e o selo (ex.: "Férias até 11/12"); abaixo, "Próximas duas semanas" com as próximas ausências (ex.: "Falta em 08/12"). Fonte: Ausencia.

**Regras envolvidas:** RN-02, RN-07, RN-09 (arquivados continuam nos gráficos antigos).

**Pontos de atenção**
- O rodapé do mockup cita um "painel do ADM com pendências de lançamento", em seção própria. Isso não consta no escopo da v1 do `SPEC.md` (seção 2); a decisão está em [PENDENTE-8]. Não implementar antes dela.
- O texto "Dados de exemplo" do mockup não vai para o sistema.
- O comportamento do **Modo reunião** não está desenhado e está em aberto em [PENDENTE-7].

---

## Telas ainda sem mockup

Quem for implementar deve seguir o padrão visual das telas acima e avisar quando faltar definição, em vez de inventar campos:

- Login e troca obrigatória de senha no primeiro acesso (RN-12)
- Cadastros: abas Funcionários (com redefinir senha), Atividades, Áreas prioritárias e Configurações (expediente, tempo de sessão e lançamento de férias)
- Metas e entregas dentro do projeto (fase 3)
- Modo reunião do Dashboard ([PENDENTE-7])
- Como o ADM escolhe outra pessoa para editar lançamentos e ausências de terceiros (seção 4 do `SPEC.md`)
- Mensagens de erro, estados vazios e "acesso negado"
