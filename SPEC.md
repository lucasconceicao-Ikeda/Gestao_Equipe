# Sistema de Gestão de Equipe: Especificação (v0.1)

> Fonte da verdade do projeto. Qualquer mudança de regra deve alterar este arquivo **no mesmo pull request** que altera o código.
> Itens marcados como **[PENDENTE]** ainda precisam de decisão (seção 9).

## 1. Objetivo

Dar à equipe e ao gestor uma **visão geral de em quais projetos a equipe trabalhou em cada dia**, para organização e tomada de decisão em reuniões. Não é sistema de ponto, controle de jornada ou RH, e não precisa de precisão de horas.

## 2. Escopo da primeira versão

**Dentro:** lançamento diário de atividades, faltas e abonos pelo funcionário; férias lançadas pelo gestor; cadastros (projetos, funcionários, tipos de atividade, áreas prioritárias); metas e entregas; dashboard somente leitura; backup automático.

**Fora:** aprovação de faltas/abonos/férias, exportação de relatórios (Excel/PDF), feriados e dias úteis, acesso externo (só rede interna), SSO com Windows (futuro), horas reais trabalhadas.

## 3. Ambiente

| Tema | Decisão |
|---|---|
| Usuários | 15 a 25 pessoas |
| Acesso | Navegador, rede interna, endereço do servidor (preferir nome de host, ex.: `gestao-equipe`) |
| Servidor | Windows, aplicação rodando como serviço |
| Linguagem / framework | Python + Django |
| Banco de dados | SQLite na v1 (backup = copiar arquivo). Migração para PostgreSQL possível depois |
| Login | Usuário e senha nativos do Django. Usuário = login do Windows da pessoa (prepara o SSO futuro) |
| Telas desenhadas | https://claude.ai/artifact/3JEhHQGYj2ANfnvfnchue2 (lançamento, cadastros, dashboard) |

## 4. Perfis e permissões

| Ação | Funcionário | ADM |
|---|---|---|
| Ver dashboard | Sim (somente leitura) | Sim |
| Lançar/editar/excluir **os próprios** lançamentos de atividade | Sim | Sim |
| Lançar/editar/excluir **as próprias** faltas e abonos | Sim | Sim |
| Editar lançamentos e ausências de **outras pessoas** | Não | Sim |
| Lançar férias | Não | Sim |
| Cadastros (projetos, funcionários, atividades, áreas, configurações) | Não | Sim |
| Metas e entregas | Não | Sim |

As permissões são verificadas **no servidor**, nunca apenas escondendo botões.

## 5. Regras de negócio

**Lançamentos**
- **RN-01** Um lançamento de atividade é: funcionário + data + projeto + tipo de atividade + observação opcional. **Não guarda horas nem fração.**
- **RN-02** A divisão do dia é **calculada na consulta**: fração = 1 ÷ N, onde N = número de lançamentos do funcionário naquela data. Horas = fração × expediente. O expediente é uma configuração do ADM (padrão **9 h**). Exemplo: 2 lançamentos = 4,5 h cada; 3 lançamentos = 3 h cada; 4 = 2,25 h cada. A divisão é igual e **não** reflete o esforço real, e isso é intencional.
- **RN-03** Não pode haver dois lançamentos iguais (mesmo funcionário, data, projeto e tipo de atividade).
- **RN-04** O funcionário só escolhe projeto e tipo de atividade entre itens **não arquivados**.

**Ausências**
- **RN-05** Falta e abono são lançados pelo próprio funcionário, para datas passadas ou futuras, sem aprovação, com observação opcional. Valem o **dia inteiro** (v1).
- **RN-06** Férias são lançadas **somente pelo ADM**, com data de início e fim.
- **RN-07** Em dia com falta, abono ou férias, **não se lança atividade**. O dia aparece como ausência no dashboard. O comportamento ao lançar ausência em dia que já tem atividade está em aberto **[PENDENTE-3]**.

**Edição e histórico**
- **RN-08** O funcionário edita e apaga livremente os próprios registros. Toda alteração fica no histórico (quem, quando, antes e depois). O ADM pode editar qualquer registro.

**Cadastros**
- **RN-09** "Remover" projeto, funcionário, tipo de atividade ou área prioritária significa **arquivar**: some das listas de escolha, mantém o histórico e os gráficos antigos. Exclusão definitiva só para cadastros sem nenhum lançamento, e só pelo ADM.
- **RN-10** Projetos pertencem ao ADM: **não há responsável por projeto**.
- **RN-11** Hierarquia de planejamento: Projeto → Meta → Entrega. A **área prioritária** fica no projeto e na entrega; a entrega herda a do projeto quando não preenchida **[PENDENTE-1]**.

**Login**
- **RN-12** Só o ADM cria funcionários (não existe auto-cadastro). Senha inicial definida pelo ADM; troca obrigatória no primeiro acesso. Senha esquecida: o ADM redefine. Sessão expira após inatividade (padrão 8 h).

## 6. Modelo de dados

Os nomes abaixo são conceituais. Os nomes reais no código seguem a decisão 5 (seção 9).

| Tabela | Campos principais |
|---|---|
| **Funcionario** | nome, usuário (único), senha (hash), perfil (ADM/Funcionário), ativo/arquivado |
| **AreaPrioritaria** | nome, ordem de prioridade, arquivada |
| **Projeto** | nome, descrição, área prioritária, data de início, data de entrega, status, arquivado |
| **TipoAtividade** | nome, arquivado |
| **Lancamento** | funcionário, data, projeto, tipo de atividade, observação, criado em, alterado em. Único por (funcionário, data, projeto, tipo de atividade) |
| **Ausencia** | funcionário, tipo (falta/abono/férias), data início, data fim, observação, lançado por |
| **Meta** | projeto, descrição, data-alvo |
| **Entrega** | meta, descrição, prazo, área prioritária (opcional, herda do projeto), status |
| **Configuracao** | chave, valor (ex.: `expediente_horas` = 9) |
| **HistoricoAlteracao** | usuário, data/hora, tabela, registro, valor antes, valor depois |
| **RegistroBackup** | data/hora, resultado, nome do arquivo |

Relações: AreaPrioritaria 1–N Projeto 1–N Meta 1–N Entrega; Funcionario 1–N Lancamento N–1 Projeto; Lancamento N–1 TipoAtividade; Funcionario 1–N Ausencia.

## 7. Telas

| Tela | Quem acessa | Conteúdo |
|---|---|---|
| **Lançamento semanal** | Todos | Navegação por semana; cartão por dia com atividades e horas calculadas; formulário (Atividade/Falta/Abono, data, projeto, atividade, observação). Férias aparecem bloqueadas |
| **Cadastros** | ADM | Abas Projetos, Funcionários, Atividades, Áreas prioritárias, Configurações (inclui férias); lista + formulário; Arquivar/Restaurar |
| **Dashboard** | Todos (leitura) | Filtros (período, projeto, funcionário, tipo de atividade, área); Gantt; funcionários × dias por projeto; visão do setor (esforço dividido ou dias com atividade); próximas entregas; disponibilidade da equipe; Modo reunião |

Fontes dos gráficos: esforço = soma das frações (RN-02); "dias com atividade" = datas distintas com lançamento; Gantt = datas do projeto e prazos das entregas; disponibilidade = Ausencia.

## 8. Fases

1. **Fundação:** banco, login, perfis, cadastros (funcionários, projetos, áreas, atividades, configurações)
2. **Lançamentos:** atividades, faltas, abonos e férias, com as regras da seção 5
3. **Planejamento:** metas, entregas, datas e próximas entregas
4. **Dashboard:** filtros, Gantt e gráficos, Modo reunião
5. **Operação:** backup automático (diário, retenção 30 diários + 6 semanais, cópia em outro disco/máquina, teste de restauração), serviço do Windows, auditoria
6. **Futuro:** SSO com Windows (via IIS, junto com a TI)

## 9. Decisões em aberto

| # | Questão | Proposta atual |
|---|---|---|
| 1 | Área prioritária no projeto, na entrega ou nos dois? | Nos dois, entrega herda do projeto |
| 2 | Falta de meio período? | Só dia inteiro na v1 |
| 3 | Lançar ausência em dia que já tem atividade? | Bloquear e pedir para apagar a atividade antes |
| 4 | Lançamento em fim de semana/feriado? | Permitir (sem calendário de feriados na v1) |
| 5 | Idioma do código: nomes em português ou inglês? | Código e banco em inglês; telas e documentação em português |
| 6 | Onde hospedar o repositório Git? | A definir com a TI |
| 7 | O Modo reunião do dashboard faz parte do projeto? | Adiado: fora da v1 até a equipe decidir se ele entra. Se entrar, proposta: tela cheia, sem menu nem edição, um bloco do dashboard por vez, com botões Anterior/Próximo, respeitando os filtros escolhidos antes de entrar |
| 8 | O painel do ADM com pendências de lançamento entra na v1? | Fora da v1: o sistema é visão geral da equipe, não controle de jornada. Se entrar depois, será uma seção própria só para ADM, listando dias de segunda a sexta sem lançamento e sem ausência, por funcionário |
| 9 | Quais são os status do projeto e como se relacionam com o arquivamento? | Status: Planejado, Em andamento e Concluído. "Arquivado" é um indicador separado do status (RN-09): o projeto arquivado aparece em cinza com o selo "Arquivado" e mantém o status que tinha |
