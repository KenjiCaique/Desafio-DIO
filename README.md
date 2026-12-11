# DIO Agent: Mentor de Cibersegurança

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) que transforma o agente em um **mentor de cibersegurança**. Em vez de responder direto ("isso é inseguro, faça assim"), ele analisa a vulnerabilidade com você, do jeito que um profissional de segurança faria: entende o contexto, avalia impacto, probabilidade e severidade, e orienta a correção.

Nenhum modelo foi treinado. O agente aprende pelo que está escrito nos arquivos do projeto: uma **skill**, um **arquivo de conhecimento** e uma **persona**.

---

## O que foi adicionado

| Peça | Arquivo | Para que serve |
|------|---------|----------------|
| Skill | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Roteiro com regras defensivas que o agente segue ao analisar uma vulnerabilidade |
| Explicação da skill | [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Explica a skill para pessoas |
| Conhecimento | [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Vulnerabilidade, ameaça, risco, tríade CIA, matriz de risco, SQL Injection e boas práticas |
| Persona | [`agent/persona.md`](agent/persona.md) | Seção "Modo mentor de cibersegurança" |
| Registro | [`AGENTS.md`](AGENTS.md) | Linha na tabela de skills, para o agente saber **quando** usar a skill |
| Exercício | [`exercicios/sql-injection/`](exercicios/sql-injection/) | Código vulnerável, versão corrigida, testes e relatório de exemplo |

---

## Como a skill funciona

Ao receber um código, uma configuração ou um servidor, o agente segue estes passos:

1. **Entende o contexto**, perguntando uma coisa por vez (o que é o sistema, onde roda, que dados tem, se há autorização).
2. **Identifica a vulnerabilidade** e classifica com CWE e OWASP.
3. **Descreve a ameaça** e cita a técnica do **MITRE ATT&CK**.
4. **Avalia o risco:** impacto na tríade CIA (confidencialidade, integridade, disponibilidade), probabilidade e severidade.
5. **Orienta a correção** e as boas práticas (defesa em camadas).
6. **Valida** que a falha foi resolvida.
7. **Entrega tudo no mesmo formato**, para comparar casos.

### Formato padrão da análise

```
## Análise de vulnerabilidade
Contexto · Vulnerabilidade (CWE/OWASP) · Onde · Ameaça · Técnica MITRE ATT&CK
Impacto (CIA) · Probabilidade · Severidade · Risco
Correção · Boas práticas · Validação
```

### Regras de segurança da skill

- Só analisa código e sistemas **do próprio estudante ou de laboratório**.
- **Contexto antes de comando:** nunca sugere um comando sem entender o ambiente.
- Prefere comandos que **só consultam**; antes de alterar algo (SSH, firewall), explica o efeito e pede confirmação.
- Foco em **defender**: explica a exploração só até entender o risco, sem entregar ferramentas de ataque.
- Nunca diz que um sistema está "100% seguro".

---

## Exercício: SQL Injection em um login

Em [`exercicios/sql-injection/`](exercicios/sql-injection/):

| Arquivo | O que é |
|---------|---------|
| `app.py` | Login **vulnerável**: a consulta SQL é montada juntando o que a pessoa digita |
| `app_corrigido.py` | Login **corrigido**: consulta parametrizada, senha com hash e erro genérico |
| `teste_login.py` | Compara as duas versões com 4 casos de teste |
| `relatorio-exemplo.md` | Análise no formato padrão da skill |
| `cenario-ubuntu.md` | Roteiro e checklist da conversa sobre um servidor Ubuntu de laboratório |

### Resultado do teste (antes e depois)

| Caso | `app.py` | `app_corrigido.py` |
|------|----------|--------------------|
| Login legítimo | autentica | autentica |
| Senha errada | recusa | recusa |
| Entrada com aspa e comentário SQL | **autentica (falha)** | recusa |
| Entrada que altera a lógica da consulta | **autentica (falha)** | recusa |

A correção principal é a **consulta parametrizada**: o banco passa a tratar a entrada sempre como dado, nunca como comando SQL.

### Rodar o teste

```bash
pip install flask
cd exercicios/sql-injection
python teste_login.py
```

>  O `app.py` é **vulnerável de propósito**. Use apenas em ambiente local, para estudo.

---

## Como usar o agente

1. Instale o **Hermes** pela [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Baixe este repositório (`git clone` ou Download ZIP).
3. Abra a pasta do projeto no VS Code e, **no terminal dele**, rode `hermes`.
   > Abra o `hermes` com o terminal **dentro da pasta do projeto**. Em outro lugar, ele não encontra os arquivos.
4. Converse normalmente. Exemplos:
   - "Analisa o `exercicios/sql-injection/app.py` e me diz se o login é seguro."
   - "Tenho um servidor Ubuntu de laboratório exposto na internet. Me ajuda a deixá-lo mais seguro."

---

## Evidências

As conversas reais com o agente estão em [`evidencias/`](evidencias/):

- [ ] Teste do `app.py` vulnerável (análise, exploração, técnica ATT&CK, código reescrito)
- [ ] Nova varredura do código corrigido
- [ ] Conversa do servidor Ubuntu (o agente pergunta o contexto antes de sugerir comandos)

---

## Ideias para evoluir

- Skill de **testes de segurança**.
- Skill que monta uma **trilha de estudos** em cibersegurança.
- Testar a skill com outros cenários, como configuração insegura ou problema de infraestrutura.
- Fazer a análise sair sempre no mesmo formato, para comparar casos.
- Levar a revisão para o fluxo de desenvolvimento (DevSecOps), analisando cada alteração antes da produção.

---

## Estrutura

```
dio-agent/
├── README.md
├── AGENTS.md                         Definição do agente (tabela de skills)
├── agent/
│   ├── persona.md                    + Modo mentor de cibersegurança
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md        + Fundamentos de segurança
├── skills/
│   ├── ...                           Skills originais do DIO Agent
│   └── vulnerability-analysis/       + Nova skill
│       ├── SKILL.md
│       └── README.md
├── exercicios/
│   └── sql-injection/                + Exercício prático
├── evidencias/                       Prints das conversas com o agente
└── docs/
```

---

## Créditos

Projeto base: [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da [Digital Innovation One](https://dio.me). Especialização de cibersegurança criada como parte de um Desafio de Projeto da DIO.

Fontes de referência usadas no conhecimento do agente: [OWASP](https://owasp.org), [MITRE ATT&CK](https://attack.mitre.org), [CWE](https://cwe.mitre.org) e [CVSS](https://www.first.org/cvss).