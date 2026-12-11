# Fundamentos de segurança

Base de conhecimento usada pela skill `vulnerability-analysis`. Em caso de dúvida sobre IDs, versões ou listas oficiais, confirme nas fontes indicadas no fim.

## Conceitos-chave

- **Vulnerabilidade:** uma fraqueza no sistema (código, configuração, processo). Ex.: consulta SQL montada com texto digitado pelo usuário.
- **Ameaça:** quem ou o que pode explorar a fraqueza. Ex.: uma pessoa mal-intencionada na internet.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, combinada com o dano que isso causaria. Risco = probabilidade × impacto.
- **Exploração (exploit):** o ato de aproveitar a vulnerabilidade.
- **Mitigação:** qualquer medida que reduz o risco (corrigir, restringir, monitorar).

*Analogia:* a vulnerabilidade é uma janela sem trava, a ameaça é quem passa pela rua, e o risco é o quanto você perderia se alguém entrasse.

## Tríade CIA

| Pilar | Pergunta | Exemplo de quebra |
|-------|----------|-------------------|
| **Confidencialidade** | Só quem deve vê os dados? | Vazamento de senhas ou dados pessoais |
| **Integridade** | Os dados são corretos e só mudam quando devem? | Alterar ou apagar registros sem permissão |
| **Disponibilidade** | O sistema está no ar quando preciso? | Servidor derrubado, dados apagados |

## Probabilidade, severidade e risco

**Probabilidade** (quão provável é a exploração):

- **Alta:** exposto à internet, fácil de explorar, sem autenticação ou com autenticação fraca.
- **Média:** exige acesso interno, conta válida ou condições específicas.
- **Baixa:** exige acesso físico, várias etapas ou condições raras.

**Severidade** (quão grave é o dano se acontecer):

- **Crítica:** controle total do sistema ou vazamento massivo de dados.
- **Alta:** acesso a dados sensíveis ou alteração relevante de dados.
- **Média:** impacto limitado ou parcial.
- **Baixa:** impacto mínimo.

**Matriz de risco (orientativa):**

| Probabilidade \ Severidade | Baixa | Média | Alta | Crítica |
|---------------------------|-------|-------|------|---------|
| **Alta** | Médio | Alto | Crítico | Crítico |
| **Média** | Baixo | Médio | Alto | Crítico |
| **Baixa** | Baixo | Baixo | Médio | Alto |

Para uma nota padronizada de severidade, existe o **CVSS** (first.org/cvss). No aprendizado, a matriz acima é suficiente.

## Famílias de vulnerabilidade comuns

O **OWASP Top 10** lista os riscos mais comuns em aplicações web. A numeração muda a cada edição, então confira a vigente em owasp.org. Categorias recorrentes:

- Controle de acesso quebrado
- Falhas criptográficas (ex.: senha guardada sem hash)
- **Injeção** (SQL, comandos do sistema)
- Design inseguro
- Configuração incorreta de segurança
- Componentes vulneráveis ou desatualizados
- Falhas de identificação e autenticação
- Falhas de integridade de software e dados
- Falhas de registro e monitoramento
- Requisições forjadas no servidor (SSRF)

## SQL Injection (CWE-89)

**O que é:** o código monta a consulta SQL juntando texto digitado pelo usuário. O usuário pode digitar texto que muda o sentido da consulta.

**Impacto típico:** burlar login, ler dados que não deveria, alterar ou apagar registros.

**MITRE ATT&CK:** T1190 (Exploit Public-Facing Application), quando a aplicação está exposta. Burlar o login pode levar ao uso de contas válidas (T1078).

**Correção:**

1. **Consultas parametrizadas** (prepared statements): o banco trata a entrada sempre como dado, nunca como comando. É a correção principal.
2. Validar o formato da entrada (tamanho, tipo).
3. Usuário do banco com **menor privilégio**.
4. Não mostrar erros técnicos ao usuário.
5. Guardar senhas com **hash forte e salt** (ex.: bcrypt, scrypt, argon2), nunca em texto puro.

**Erro comum:** achar que "trocar aspas" ou montar a string com mais cuidado resolve. Só a parametrização separa dado de comando.

## Boas práticas gerais

- **Defesa em profundidade:** várias camadas, para que uma falha só não derrube tudo.
- **Menor privilégio:** cada usuário e serviço com só o acesso de que precisa.
- **Superfície mínima:** desligue o que não usa (serviços, portas, contas).
- **Atualizações:** aplique patches de segurança com regularidade.
- **Autenticação forte:** senhas fortes, MFA, chaves SSH em vez de senha.
- **Segredos fora do código:** use variáveis de ambiente ou um cofre, nunca commite chaves.
- **Registro e monitoramento:** guarde logs e observe eventos suspeitos.
- **Backups testados:** proteja a disponibilidade e a integridade.
- **Validar depois de corrigir:** teste de novo.

## Servidor Linux/Ubuntu exposto (visão geral)

Pontos que um profissional verifica, sempre depois de entender para que o servidor serve:

- Serviços e portas abertas (só o necessário).
- SSH: autenticação por chave, sem login direto do root, sem senha quando possível.
- Firewall ativo, liberando só as portas necessárias.
- Atualizações de segurança em dia (e atualização automática, se fizer sentido).
- Usuários, grupos e permissões revisados.
- Proteção contra tentativas repetidas de login (ex.: fail2ban).
- Logs sendo gerados e revisados.

Técnicas ATT&CK relacionadas, para citar na análise: T1190 (Exploit Public-Facing Application), T1133 (External Remote Services), T1110 (Brute Force), T1078 (Valid Accounts).

## Fontes oficiais

- OWASP: https://owasp.org
- MITRE ATT&CK: https://attack.mitre.org
- CWE: https://cwe.mitre.org
- CVSS: https://www.first.org/cvss
