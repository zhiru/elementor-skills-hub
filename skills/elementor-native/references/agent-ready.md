# Agent Ready, SEO e respostas por IA

[English](agent-ready.en.md) · [Revisão visual](revisao.md)

Use este roteiro em sites WordPress autorizados. Separe o diagnóstico do domínio, a página publicada e os arquivos que o agente conseguiu ler. A pontuação do Elementor mede os critérios daquele scanner. Ela não prevê posição na busca, citações em respostas de IA ou conversões.

## Como reproduzir

1. Em **Elementor → Agent Ready**, anote data, nota, verificações, amostra de páginas e módulos ativos. Se o MCP oferecer a operação de leitura, comece por `agent_ready_scan` com `action=read`. Confira o campo `retryAt` antes de `action=run`. Uma nova execução atualiza o relatório salvo.
2. Fora da sessão administrativa, abra a home, a URL canônica, o índice indicado no robots.txt e o XML de páginas apontado pelo índice. Confira status, tipo e conteúdo. Uma tela de desafio pode responder com HTTP 200. Verifique se o elemento `loc` de uma entrada `url` contém a canônica exata.
3. Salve localmente o HTML original, o XML com raiz `urlset`, o llms.txt e, se disponível, o JSON do relatório. Use arquivos de tamanho razoável. Não versione material de clientes, cookies, relatórios completos ou exportações administrativas. O exemplo incluído é fictício.

Na pasta da skill, execute com Python 3.10 ou superior.

```sh
python scripts/agent_ready.py --report assets/agent-ready.example.json
python scripts/agent_ready.py --html pagina.html --url https://example.org/sobre/ --sitemap paginas.xml --llms llms.txt
```

Os argumentos podem ser combinados. O script trabalha sem rede. Aceita JSON com `checks` na raiz ou em `report`. Código 0 indica leitura concluída, inclusive quando há alertas. Código 2 indica entrada inválida. O script conta tags e identifica tipos de schema. Revise o texto, a visibilidade e os vínculos entre entidades separadamente.

| Evidência | Interpretação e ação |
|---|---|
| `verify_access` | Mensagens de bloqueio ou tempo esgotado. Compare o horário e as URLs com os registros do provedor. Confira a identidade do serviço antes de discutir qualquer exceção. Preserve as proteções do site. |
| `review` | Verificações com falha ou resultado parcial. Inspecione a saída real e identifique o componente responsável. |
| `unscored` ou `unknown` | Pontuação zero possível, item fora do cálculo ou estado desconhecido. Leia a descrição original antes de priorizar. |
| Sitemap existe, mas a página falta | Confira indexação, canônica, exclusões e cache. Se autorizado, regenere o índice pelo plugin, restaure ajustes temporários e confira o XML público de novo. |
| `heading_first` falso | Identifique o gerador do llms.txt. Mantenha um só responsável. Verifique se o primeiro título identifica a organização e se os links são públicos e atuais. |
| Módulo ativo e teste falhou | Compare o conteúdo entregue com o painel, incluindo cache, HTML inicial e recursos carregados por JavaScript. Exponha ações WebMCP apenas quando houver um caso de uso autorizado. |

## Página institucional

- Defina a organização, atividade, público e localidades a partir de fontes verificadas. Revise também a identidade global no plugin de SEO. Mantenha dados pessoais de autoria separados da identidade comercial.
- Use um H1 claro, título, descrição, idioma, canônica e links internos. Dê uma resposta direta no início e use perguntas reais. Confira contato, política de privacidade e destinos de botões.
- Revise o grafo inteiro. Uma página institucional pode usar `AboutPage` e a propriedade `about` para identificar a `Organization`. Use IDs estáveis. Evite marcar a página como notícia ou repetir entidades desconectadas. As perguntas e respostas estruturadas devem refletir o conteúdo visível.
- Ao migrar uma página, preserve o endereço, guarde uma cópia recuperável e confira revisões pendentes. Se a prévia retornar 500, teste em rascunho com Canvas e reintroduza cabeçalho e rodapé individualmente. Confira a presença de formulários e âncoras em cada configuração. Trate o isolamento como diagnóstico local.
- Valide no editor, depois na página pública sem sessão. Confira imagens, animações reversíveis, redução de movimento e dados estruturados. Revalide apenas os caches relevantes. Registre separadamente o que foi confirmado, o que ficou inconclusivo e a próxima ação.

## Referências

Consulte os [módulos do Elementor](https://elementor.com/help/understand-elementor-agent-ready-for-ai-integration/), o [cache de sitemap do Rank Math](https://rankmath.com/kb/exclude-sitemaps-from-caching/) e o [tipo AboutPage](https://schema.org/AboutPage).
