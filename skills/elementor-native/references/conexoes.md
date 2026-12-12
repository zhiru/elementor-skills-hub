# Escolha da conexão

## Diagnóstico inicial

Registre o modo do editor, o tipo do documento, o template de página, o kit e os widgets que já renderizam no site. Confira se o conector consegue ler conteúdo, listar controles, inserir elementos, alterar estilos, criar rascunhos e publicar. São capacidades independentes.

| Cenário observado | Como agir |
|---|---|
| MCP com catálogo de widgets | Consulte o esquema de cada tipo, incluindo containers. Crie um bloco de teste em rascunho e releia os valores salvos antes de repetir o padrão. |
| MCP com composição atômica | Confira os experimentos ativos, os recursos e os identificadores aceitos. Use os IDs devolvidos na gravação. Se houver simulação, valide antes de persistir. |
| Composição bloqueada por recurso inativo | Preserve a configuração global. Verifique se o editor clássico aceita importação de template ou se existe um caminho de gravação autorizado para os elementos clássicos. |
| Exportação e importação pelo editor | Exporte uma pequena região representativa da instalação, reproduza seu formato e importe num documento de teste. Confirme IDs de mídia, tipografia e cores no destino. |
| Ambiente WordPress administrado | Quando permitido, inspecione o registro local de widgets e controles. Prefira a API de documentos compatível com a instalação. Valide a leitura após cada gravação. |
| Sem acesso ao editor | Entregue template e relatório local, identificando os testes que dependem de acesso ao site. |

## Como evitar perda de conteúdo

- Compare a revisão ou o conteúdo atual com a cópia de partida imediatamente antes da gravação. Se outra pessoa alterou o documento, preserve as mudanças e reconcilie as diferenças.
- Uma resposta HTTP de sucesso pode acompanhar campos descartados. Compare o conteúdo persistido, o HTML renderizado e os controles do painel.
- O campo interno `_elementor_data` pode ser uma string JSON. Confirme o formato exposto no destino. Não presuma que a API REST permite gravar metadados protegidos.
- Prefira uma cópia em rascunho numa migração. Ao concluir, preserve o endereço, o título, os metadados, as condições de exibição e as integrações da página original.
- Evite limpar o cache do site inteiro para corrigir um documento. Compare o estado do editor, a prévia e o acesso público antes de atuar na camada responsável.
- Mantenha credenciais no conector ou no gerenciador de segredos do ambiente. Remova dados pessoais de exemplos e relatórios públicos.
