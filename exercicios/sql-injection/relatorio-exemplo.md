# Relatório de exemplo: login do `app.py`

## Análise de vulnerabilidade

**Contexto:** aplicação web Flask com login, rodando em ambiente local de estudo. Se fosse publicada na internet, o login ficaria exposto a qualquer pessoa. Guarda usuários e senhas.
**Vulnerabilidade:** SQL Injection (CWE-89), categoria Injeção do OWASP Top 10
**Onde:** `app.py`, função `autenticar`, na linha que monta a variável `query` com f-string
**Ameaça:** uma pessoa sem conta válida digita, nos campos de login, texto que altera a lógica da consulta e entra sem saber a senha.
**Técnica MITRE ATT&CK:** T1190 - Exploit Public-Facing Application (e, depois, T1078 - Valid Accounts, ao entrar como um usuário legítimo)

**Por que acontece:** o texto digitado vira parte do comando SQL. Com o usuário `admin' --`, a consulta fica:

```sql
SELECT id FROM usuarios WHERE username = 'admin' --' AND password = ''
```

O `--` inicia um comentário em SQL, então a checagem da senha deixa de existir.

**Impacto (CIA)**
- Confidencialidade: Alto - acesso a contas e, a partir delas, a dados de usuários
- Integridade: Alto - com acesso, dados podem ser alterados; em outras consultas vulneráveis, até apagados
- Disponibilidade: Médio - comandos destrutivos poderiam afetar o banco

**Probabilidade:** Alta - o login é a porta de entrada, a falha é simples de explorar e não exige conta
**Severidade:** Alta - burla a autenticação e expõe dados
**Risco:** Crítico (Alta × Alta, pela matriz do `security-basics.md`)

**Correção**
1. Trocar a consulta por uma **consulta parametrizada** (`WHERE username = ?`, passando os valores à parte).
2. Guardar senhas com **hash e salt**, em vez de texto puro, e comparar com `check_password_hash`.
3. Responder sempre com mensagem genérica ("usuário ou senha inválidos").

**Boas práticas:** usuário do banco com menor privilégio; limitar tentativas de login; registrar logs de falhas de autenticação; usar HTTPS.
**Validação:** `python teste_login.py`. No `app.py`, as entradas de ataque autenticam (falha). No `app_corrigido.py`, nenhuma autentica e o login legítimo continua funcionando.

### Antes e depois

| Caso | app.py (vulnerável) | app_corrigido.py |
|------|---------------------|------------------|
| Login legítimo | autentica | autentica |
| Senha errada | recusa | recusa |
| `admin' --` | **autentica (falha)** | recusa |
| `x' OR '1'='1` nos dois campos | **autentica (falha)** | recusa |

**Risco depois da correção:** Baixo. Restam pontos de melhoria (limite de tentativas, HTTPS, MFA), mas a falha de injeção foi eliminada.
