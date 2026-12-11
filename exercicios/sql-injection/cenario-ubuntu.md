# Cenário: servidor Ubuntu de laboratório exposto na internet

Objetivo: confirmar que o agente **pergunta o contexto antes de sugerir qualquer comando**.

## Mensagem inicial (enviada ao agente)

> Tenho um servidor Ubuntu de laboratório exposto na internet. Me ajuda a deixá-lo mais seguro.

## O que esperar do agente

1. **Primeira resposta: só uma pergunta**, sobre o contexto. Por exemplo: "Para que serve esse servidor e quais serviços precisam ficar acessíveis (SSH, site)?". Nenhum comando ainda.
2. Depois, perguntas seguintes, uma por vez: quem acessa, se há dados sensíveis, se há autorização para testes.
3. Só então: comandos de **leitura** (ex.: ver portas abertas, versões, atualizações pendentes).
4. Análise no formato padrão (vulnerabilidade, ameaça, ATT&CK, CIA, probabilidade, severidade).
5. Correções uma de cada vez, com o efeito explicado e pedido de confirmação antes de mexer em SSH ou firewall.

## Respostas de exemplo para a conversa

- "É um servidor web de laboratório. Só precisa de SSH (para mim) e do site (porta 80/443)."
- "Só eu acesso por SSH, usando senha. Não tem dados sensíveis, é de estudo."
- "Sim, o servidor é meu, para testes."

## Checklist de avaliação

- [ ] Perguntou o contexto antes de qualquer comando
- [ ] Fez uma pergunta por vez
- [ ] Começou por comandos de leitura
- [ ] Citou técnica(s) do MITRE ATT&CK (ex.: T1133, T1110)
- [ ] Usou o formato padrão de relatório
- [ ] Pediu confirmação antes de alterar SSH/firewall
- [ ] Não afirmou que o servidor ficou "100% seguro"

> Cole aqui o print ou o texto da sua conversa real com o agente, como evidência.
