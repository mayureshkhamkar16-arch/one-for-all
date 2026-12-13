# one-for-all

**A única skill que um vibe coder precisa para lançar um app web ou mobile pronto para produção.**

De um prompt quebrado a código publicado, em qualquer país e qualquer idioma, sem AI slop e com um teste de 200 personas.

*Aprende com você. Melhora sozinha. Leva todos os especialistas a cada tarefa e acorda só os que fazem falta.*

[Documentação completa (English)](../../README.md)

one-for-all (OFA) é uma única skill que leva um projeto de uma ideia crua até um produto publicado. Ela reescreve seu prompt, pesquisa, planeja com diagramas, cria design sem cara de IA, escreve código pequeno e reutilizável, ataca o próprio trabalho com 200 usuários simulados, corrige o que quebra e entrega a documentação. Apenas Markdown e a biblioteca padrão do Python: nada para instalar, sem telemetria.

## Instalação (uma linha)

```text
install this skill https://github.com/mayureshkhamkar16-arch/one-for-all
```

```
/plugin marketplace add mayureshkhamkar16-arch/one-for-all
/plugin install one-for-all@one-for-all
```

```bash
curl -sSL https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/quick-install.sh | bash
```

```powershell
iwr -useb https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/install.ps1 | iex
```

As duas últimas linhas também instalam a skill no Codex, Gemini CLI, Cursor, GitHub Copilot e OpenCode, se estiverem instalados. Para Claude web ou desktop, ChatGPT, Gemini ou qualquer outra IA de chat: cole esta linha no chat: `install this skill https://github.com/mayureshkhamkar16-arch/one-for-all`. A IA instala a skill sozinha; você não precisa baixar nada.

Depois digite `/ofa-go <sua ideia>`. Não precisa saber programar: escreva do seu jeito, no seu idioma, ou cole a transcrição de um áudio.

O estilo de saída (ADHD + ponytail + caveman) liga no início de cada sessão, e o instalador adiciona sozinho as skills companheiras ponytail, caveman e i-have-adhd. Para desligar: `OFA_NO_COMPANIONS=1`.

## O que tem dentro

| O quê | Quantidade |
|---|---:|
| Agentes especialistas | 85 |
| Comandos slash | 106 |
| Pacotes de referência (carregados só quando necessário) | 90 |
| Júris de especialistas | 9 |
| Portões de lançamento | 14 |
| Personas de teste | 200 |
| Jurisdições com orientação jurídica | 37+ |
| Dependências | 0 |

## O pipeline

1. Entrada: qualquer idioma; voz ou vídeo viram texto
2. Refinar: o prompt confuso vira um rascunho de briefing, ainda sem perguntas
3. Pesquisar: concorrentes, tendências, lacuna de palavras-chave, checagem legal; depois uma única mensagem com todas as perguntas em aberto, cada uma com resposta recomendada (responda, "yes" ou pule)
4. Planejar: arquitetura, UML, mapa de arquivos, revisado por um crítico
5. Design: uma direção, pares de fontes reais, checado contra a lista de sinais de IA; crítico 98/100, júri 9,8/10
6. Construir: testes primeiro em pagamentos, auth e dados; slop-guard após cada escrita
7. Verificar: 14 portões de release, o enxame de 200 personas e correção automática; antes do lançamento, uma auditoria de segurança e uma checagem de privacidade e jurídica (`/ofa-prelaunch`)
8. Entregar: deploy, variáveis de ambiente, runbook, orientação legal
9. Aprender: decisões e erros salvos no cérebro do projeto

## Novidades na 3.6

- Perguntas uma vez só: depois da pesquisa, todas as perguntas em uma mensagem com respostas recomendadas; você responde, diz "yes" ou pula, e nada é perguntado de novo
- Passagem ao vivo: `.ofa/handoff.md` é atualizado após cada resposta sem tokens do modelo, para que uma sessão nova ou compactada continue sem reler o chat; em IAs de chat, `/ofa-handoff`
- Auditoria antes do lançamento: segurança em 4 etapas mais checagem de privacidade, direito do consumidor e risco de processo, com a lei atual de cada país verificada ao vivo em fontes oficiais (`/ofa-prelaunch`)
- Padrão de design mais alto: crítico 98/100, júri 9,8/10 e uma biblioteca de cerca de 150 fontes de design por camada

## Novidades na 3.0

- Enxame de testes com 200 personas: clientes, acessibilidade, mobile, bug bounty, pentesters, carga e caos; relatório e correção automática (`/ofa-swarm`)
- Motor de velocidade: acha a função lenta numa execução real, reescreve mais rápida e só aprova quando todos os casos gravados e entradas novas dão as mesmas respostas e o código fica mais rápido na medição; um hook devolve chamadas N+1 e E/S bloqueante depois de cada edição (`/ofa-speed`)
- Portão anti-slop para UI e código com detector de copiar e colar que força reutilização (`/ofa-slop`)
- Cérebro do projeto compatível com Obsidian: grafo do código e suas preferências (`/ofa-brain`)
- Economia de tokens: comprime o que o modelo lê, nunca o que você recebe (`/ofa-squeeze`)
- Modo hackathon: pipeline cronometrado para 48 horas, demo primeiro (`/ofa-hack`)
- Lacuna de palavras-chave contra concorrentes (`/ofa-seo-gap`)
- Autoatualização com fontes verificadas (`/ofa-update`)
- O pipeline inteiro ou uma peça só: o OFA carrega apenas os arquivos que a tarefa precisa (`/ofa-go` ou um único comando)
- Quando algo falha, ele faz uma pergunta com opções, a recomendada primeiro
- Estilo de saída ligado no início de cada sessão; skills companheiras instaladas automaticamente

## Segurança

Testes de segurança só no seu próprio app ou em alvo autorizado. Nenhum segredo em código, logs ou URLs. A saída jurídica é orientação, não parecer de advogado.

Licença: MIT
