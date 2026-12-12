# Elementor Skills Hub

**Português (Brasil)** · [English](README.en.md)

**20 skills originais de 5 projetos e uma skill integrada em português para construir páginas editáveis no Elementor.**

[Baixar a skill integrada](https://github.com/zhiru/elementor-skills-hub/releases/latest/download/elementor-native.zip) · [Explorar as 20 skills](CATALOGO.md) · [Abrir o guia principal](skills/elementor-native/SKILL.md) · [Ver créditos](CREDITOS.md)

A ideia é simples. Quem mantém o site precisa conseguir clicar em um título, trocar uma imagem e alterar um botão diretamente no painel do Elementor. A skill `elementor-native` ajuda o agente a decompor layouts, escolher controles e verificar o resultado.

## Instalação

1. Baixe o ZIP acima e extraia a pasta `elementor-native`.
2. Coloque a pasta no diretório de skills do seu cliente. No Codex, use `$CODEX_HOME/skills/` ou `~/.codex/skills/` quando a variável estiver ausente. No Claude Code, use `~/.claude/skills/`.
3. Inicie uma nova sessão. Confira se o arquivo principal está em `skills/elementor-native/SKILL.md`, sem duplicar o nome da pasta.

O ZIP contém uma única entrada e os 20 guias como referências. Assim os dois guias com o nome `elementor-mcp` podem coexistir. O pacote não executa instaladores, instala plugins ou configura credenciais. A conexão com o site precisa estar disponível para edições remotas.

Os guias de terceiros mantêm os idiomas originais. A documentação do repositório está disponível em português e inglês.

## Exemplo de pedido

> Use $elementor-native para converter esta página HTML em um rascunho do Elementor. Mantenha a identidade visual e as animações de rolagem. Quero editar cada título, texto, imagem e botão pelo painel. Mostre quais recursos dependem de Pro e teste em celular e desktop.

## Qual referência usar?

| Objetivo | Onde começar |
|---|---|
| Criar ou migrar uma página | [Widgets e controles](skills/elementor-native/references/componentes.md) e [Mekko Digital](upstream/mekko-digital/skills/elementor-design-to-page/SKILL.md) |
| Trabalhar via MCP | [Guia de conexão](skills/elementor-native/references/conexoes.md), [Michael Wender](upstream/mwender/SKILL.md) e [Emery Simeon](upstream/emersimeon/files/SKILL.md) |
| Montar kits e templates | [AK Elementor Studio](upstream/abanoubkhaliil/SKILL.md) |
| Planejar um site B2B e componentes reutilizáveis | [Fluxo de Javen](upstream/javen-wangjunren/README_EN.md) |
| Validar edição e movimento | [Roteiro de revisão](skills/elementor-native/references/revisao.md) |

## Agent Ready, SEO, AEO e GEO

[Diagnóstico em português](skills/elementor-native/references/agent-ready.md) · [English](skills/elementor-native/references/agent-ready.en.md)

Compare o relatório com o HTML, o sitemap e o llms.txt salvos localmente. Experimente o verificador offline com dados fictícios.

```sh
python skills/elementor-native/scripts/agent_ready.py --report skills/elementor-native/assets/agent-ready.example.json
```

## Auditar uma exportação

Com Python 3.10 ou superior, execute na raiz do clone. O exemplo usa dois containers, dois títulos, dois editores de texto e um botão.

```sh
python skills/elementor-native/scripts/auditar.py skills/elementor-native/assets/exemplo.json --estrito
```

O auditor lê um template JSON, uma árvore de elementos ou uma resposta com `meta._elementor_data`. Ele conta elementos e identifica IDs duplicados, estruturas inválidas e widgets que merecem revisão manual. O código de saída é 0 em caso de sucesso, 1 para erros estruturais ou avisos em modo estrito e 2 para falhas de leitura ou formato. Nenhum dado é enviado para a rede.

A auditoria é estática. Confirme no editor se os controles funcionam e se o layout está correto. Os plugins e os métodos MCP disponíveis variam entre instalações.

## Reproduzir o pacote

```sh
python -m unittest discover -s tests -v
python tools/empacotar.py
```

O segundo comando produz `dist/elementor-native.zip` e o respectivo SHA-256. A pasta [upstream](upstream/) mantém as árvores originais completas. O ZIP é uma seleção portátil com os guias, modelos e recursos técnicos. Vídeos, imagens de demonstração e instaladores originais estão no repositório completo. Consulte [as versões fixadas](sources.json) e [as licenças](CREDITOS.md) antes de redistribuir.

Este projeto é independente da Elementor.
