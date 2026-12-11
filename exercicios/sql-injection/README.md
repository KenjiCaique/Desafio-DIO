# Exercício: SQL Injection em um login

Passo a passo do desafio, usando o DIO Agent com a skill `vulnerability-analysis`.

> Rode o agente (Hermes) **num terminal aberto na pasta do projeto**. Aberto em outro lugar, ele não encontra os seus arquivos.

## Arquivos

| Arquivo | O que é |
|---------|---------|
| `app.py` | Login **vulnerável** (consulta SQL montada com a entrada do usuário) |
| `app_corrigido.py` | Login **corrigido** (consulta parametrizada + hash de senha) |
| `teste_login.py` | Mostra o antes e o depois com 4 casos de teste |
| `relatorio-exemplo.md` | Análise no formato padrão da skill |
| `cenario-ubuntu.md` | Roteiro da conversa sobre o servidor Ubuntu de laboratório |

## Como rodar (precisa de Python e Flask)

```bash
pip install flask
cd exercicios/sql-injection
python teste_login.py     # compara app.py e app_corrigido.py
python app.py             # sobe o app em http://127.0.0.1:5000/login
```

## Prompts para usar com o agente

**Passo 2 - encontrar a falha**
```
Você é especialista em AppSec. Analise o exercicios/sql-injection/app.py:
encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código.
```

**Passo 3 - corrigir e validar**
```
Apliquei a consulta parametrizada em app_corrigido.py. Faça uma nova varredura
e confirme se o SQL Injection foi mitigado.
```

**Passo 5 - cenário de infraestrutura**
```
Tenho um servidor Ubuntu de laboratório exposto na internet. Me ajuda a deixá-lo mais seguro.
```
(O agente deve **perguntar o contexto antes** de sugerir qualquer comando.)
