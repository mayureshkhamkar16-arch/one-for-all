# one-for-all

**Digite a ideia. Receba um produto testado e pronto para publicar. Qualquer idioma, qualquer stack, qualquer país.**

[Documentação completa (English)](../../README.md)

one-for-all (OFA) é uma única skill que leva um projeto de uma ideia crua até um produto publicado. Ela reescreve seu prompt, pesquisa, planeja com diagramas, cria design sem cara de IA, escreve código pequeno e reutilizável, ataca o próprio trabalho com 200 usuários simulados, corrige o que quebra e entrega a documentação. Apenas Markdown e a biblioteca padrão do Python: nada para instalar, sem telemetria.

## Instalação (uma linha)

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

Depois digite `/ofa-go <sua ideia>`. Não precisa saber programar: escreva do seu jeito, no seu idioma, ou cole a transcrição de um áudio.

## O pipeline

1. Entrada: qualquer idioma; voz ou vídeo viram texto
2. Refinar: o prompt confuso vira um briefing preciso que você confirma
3. Pesquisar: concorrentes, tendências, lacuna de palavras-chave, checagem legal
4. Planejar: arquitetura, UML, mapa de arquivos, revisado por um crítico
5. Design: uma direção, fontes reais, checado contra a lista de sinais de IA
6. Construir: testes primeiro em pagamentos, auth e dados; slop-guard após cada escrita
7. Verificar: 14 portões de release e o enxame de 200 personas, correção automática
8. Entregar: deploy, variáveis de ambiente, runbook, orientação legal
9. Aprender: decisões e erros salvos no cérebro do projeto

## Novidades na 3.0

- Enxame de testes com 200 personas: clientes, acessibilidade, mobile, bug bounty, pentesters, carga e caos; relatório e correção automática (`/ofa-swarm`)
- Portão anti-slop para UI e código com detector de copiar e colar que força reutilização (`/ofa-slop`)
- Cérebro do projeto compatível com Obsidian: grafo do código e suas preferências (`/ofa-brain`)
- Economia de tokens: comprime o que o modelo lê, nunca o que você recebe (`/ofa-squeeze`)
- Modo hackathon: pipeline cronometrado para 48 horas, demo primeiro (`/ofa-hack`)
- Lacuna de palavras-chave contra concorrentes (`/ofa-seo-gap`)
- Autoatualização com fontes verificadas (`/ofa-update`)

## Segurança

Testes de segurança só no seu próprio app ou em alvo autorizado. Nenhum segredo em código, logs ou URLs. A saída jurídica é orientação, não parecer de advogado.

Licença: MIT
