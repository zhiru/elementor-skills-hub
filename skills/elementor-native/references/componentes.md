# Do desenho ao painel

| Conteúdo | Widget ou recurso | Verificação no editor |
|---|---|---|
| Faixa com duas colunas | Container pai e dois containers filhos | Alterar largura, gap e ordem no celular |
| Título principal | Título | Editar texto, tag H1 e tipografia |
| Parágrafos | Editor de texto | Corrigir uma frase sem editar a estrutura |
| Foto e logotipo | Imagem para cada anexo | Substituir pela biblioteca e conferir texto alternativo |
| Botão com ícone | Botão | Alterar rótulo, link, ícone e estado de foco |
| Lista de benefícios | Lista de ícones ou caixas independentes | Reordenar itens e trocar ícones |
| Indicadores | Contador ou Título com legenda | Editar valor, prefixo, separador e legenda |
| FAQ | Acordeão aninhado ou acordeão disponível | Incluir pergunta, editar resposta e testar teclado |
| Produtos de catálogo | Widget de produtos, loop ou imagens vinculadas | Conferir fonte de dados e destino dos links |
| Formulário | Widget de formulário disponível ou integração solicitada | Preservar IDs dos campos, destino, consentimento e validação |
| Conteúdo de um post | Tags dinâmicas e modelo de conteúdo | Testar com dois posts para detectar texto fixo indevido |
| Elemento compartilhado | Modelo, widget global ou componente compatível | Verificar se uma edição afeta outras instâncias |

## Exemplo de decomposição

Uma capa com texto, foto, botão e produto sobreposto cabe em um container horizontal com dois filhos. O primeiro contém Título, Editor de texto e Botão. O segundo contém duas Imagens. Configure a posição da sobreposição em relação ao segundo filho. No celular, teste a quebra do título e reserve espaço para a foto sobreposta. Se a imagem transmitir informação essencial, mantenha-a no fluxo de leitura.

## Quando desenvolver um widget

Se a interação exigir lógica própria e for reutilizada, defina primeiro os campos que o editor poderá alterar. Especifique valores padrão, tipos, lista repetível, breakpoints, dados dinâmicos e comportamento sem conteúdo. Verifique a necessidade de instalar um plugin e o escopo de implantação antes de alterar o site. Valide a prévia no editor e a saída pública.

## Fidelidade de estilo

Use variáveis do kit para cores e fontes compartilhadas. Para estilos locais, configure o controle do widget. Evite seletores genéricos e regras com prioridade forçada que impeçam uma alteração posterior pelo painel. Se uma parte do título precisar de uma fonte especial, preserve um único H1 e avalie uma solução que mantenha a frase editável.
