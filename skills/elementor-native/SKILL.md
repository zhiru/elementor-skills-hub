---
name: elementor-native
description: Crie ou refatore páginas editáveis no Elementor e Elementor Pro a partir de briefing, HTML, imagem ou Figma. Use para escolher widgets nativos, configurar controles visuais, montar templates JSON, operar MCP compatível e verificar a edição no painel. Inclui diagnóstico de Agent Ready, SEO, AEO e GEO.
---

# Elementor Nativo

A pessoa que mantém o site deve conseguir selecionar cada título, texto, foto e botão, editar seu conteúdo e ajustar o estilo no painel. Trate isso como critério de entrega.

## Como começar

1. Identifique o site, o documento, o status e o alcance do pedido. Diferencie o corpo da página de cabeçalho, rodapé, pop-ups, menus e configurações globais. Preserve trabalho existente e salve uma cópia recuperável antes de substituir uma página.
2. Inspecione a estrutura de uma página de referência e o catálogo disponível. Descubra se o projeto usa containers clássicos, elementos atômicos ou seções antigas. Consulte [conexões e versões](references/conexoes.md) para escolher um caminho compatível.
3. Planeje as regiões, a ordem de leitura em telas pequenas, a hierarquia dos títulos e os controles que serão entregues. Para converter HTML, inventarie também links, formulários, âncoras, conteúdo dinâmico, dados estruturados e animações.
4. Consulte [componentes e controles](references/componentes.md). Prefira um widget existente por unidade editável. Aproveite a tipografia, as cores e os estilos do kit atual. Confirme recursos Pro antes de depender deles.

## Construção

- Monte containers com nomes descritivos no Navegador. Configure direção, espaçamento, alinhamento, largura, margens e responsividade nos controles do editor. Respeite a ordem semântica do conteúdo no DOM.
- Use Título, Editor de texto, Imagem, Botão e os demais widgets do catálogo. Associe imagens aos anexos locais. Mantenha textos, imagens de conteúdo e destinos de links em campos visuais.
- Separe efeitos de conteúdo. Para movimento reversível, consulte [movimento e revisão](references/revisao.md). Quando faltar um efeito nativo, limite o código complementar ao efeito e registre onde ficou. Não agrupe seções inteiras em widgets HTML para acelerar o trabalho.
- Para conteúdo repetido, confirme se a edição deve ser independente ou sincronizada. Um componente personalizado precisa expor seus próprios controles. Evite criar dependências de plugins para resolver um layout comum.
- Ao preparar um template clássico, use [o exemplo](assets/exemplo.json) como ponto de partida. Gere novos IDs ao incorporar instâncias ao mesmo documento. Para elementos atômicos, use o esquema do servidor de destino.

## Entrega e verificação

Execute `python scripts/auditar.py caminho/do/template.json --estrito` a partir desta pasta para detectar IDs repetidos, estruturas vazias e atalhos HTML. Revise cada ocorrência e documente exceções necessárias. O relatório é estrutural.

Teste a edição e a renderização seguindo [a lista de revisão](references/revisao.md). Informe o que foi testado, os controles disponíveis, as dependências e o status da publicação. Publique somente dentro do escopo autorizado.

## Agent Ready, SEO, AEO e GEO

Ao auditar descoberta, publicação e respostas por IA, siga o [diagnóstico de acesso e conteúdo](references/agent-ready.md) ou a [versão em inglês](references/agent-ready.en.md). Compare a página pública com o relatório e os arquivos de descoberta usando `scripts/agent_ready.py`. Separe bloqueios de leitura, problemas de conteúdo e itens sem pontuação.

## Biblioteca especializada

Consulte [o índice por tarefa](references/fontes.md) quando precisar de detalhes sobre MCP, kits, sites B2B, widgets PHP, formulários, dados dinâmicos ou diagnóstico. Abra só o material necessário. Os exemplos de terceiros usam servidores e versões diferentes. Confira os controles reais antes de aplicar uma receita.
