# ilha de edição: notas do código

arquivo: `/tmp/ilha/arvore.html` (vira o index.html do artifact). não mexi em `ilha.yaml`, `arvore.yaml` nem `parte*.yaml`.
fixtures de desenvolvimento: `/tmp/ilhac/ilha.yaml` (2 temporadas de 4 cenas, combo, pendências, créditos, 2 críticos, crossover) e `/tmp/ilhac/arvore.yaml` (o arvore.yaml de hoje + 3 ramos de teste que usam marcas).

## o que mudou

### menu
- botão grande "✂ ilha de edição" (`#mIlha`) abaixo de jogar, contorno amarelo, sem pulsar. fica escondido se `ilha.yaml` não carregar.

### tela da ilha (`#ilha`)
- topo fixo ao rolar: ◂ menu, ano da temporada, nº de edições, abas por temporada (só com 2 ou mais; mostram quantas edições e ✦ quando há cena acesa nelas) e medidor de orçamento ("sobra x de y", vermelho abaixo de 20%).
- cenas em ordem, agrupadas por episódio. cada cena mostra o texto atual (a primeira `versoes[]` que vale, senão o texto da série) e a `origem` em amarelo.
- tocar na cena abre as edições: rótulo, tipo, custo, prévia, linha de combo ("combo x: 1 de 2, devolve 3") e o botão aplicar/desfazer. trancadas mostram o motivo, podendo somar mais de um:
  - "incompatível com: …" (`fechado_por` nos dois sentidos);
  - "precisa antes: …" (`precisa` com todos/algum/marcas, nomeando a edição que liga a marca) ou "não combina com: …" (nenhum);
  - "falta orçamento: custa x, sobra y".
- desfazer leva junto as edições cujo `precisa` deixa de valer, com confirmação ("desfazer x também desfaz: y").
- custo = `edicao.custo` ou `ilha.custos[tipo]`. gasto = soma dos custos menos o desconto de cada combo completo. a edição que fecha um combo cabe no orçamento já com o desconto ("custa 2, fecha o combo e devolve 3"). desfazer uma do combo devolve o desconto pro custo (toast "combo desfeito").
- combo completo: toast "combo: nome" + "n de orçamento de volta", som de conquista.
- consequência: a cada aplicar/desfazer, as cenas cujo texto mudou ganham borda acesa e etiqueta ("mudou" na cena da própria edição, "mudou por consequência" nas outras), toast com quantas e quais, e piscam quando entram na tela (IntersectionObserver; sem animação no movimento reduzido). a cena só apaga na ação seguinte depois de ter aparecido, então a que mudou em outra temporada continua acesa até você ir lá.

### fechar a temporada (`#ilhaEnd`)
- nota de 0 a 10: 5 + soma dos `peso` de `creditos` e `pendencias` que valem, limitada (arredonda em 0,1 se vier peso fracionado).
- uma linha por critério (continuidade, arco, consequência, plantio, ousadia) com a soma e "n acertos · n pendências".
- até 4 `epilogos` que valem, na ordem.
- botões: jogar a árvore com esse corte (linha inteira), rodar crítico (só com `sample`), voltar à ilha, menu.
- seções recolhíveis: o que você mexeu (lista, gasto x de y, combos fechados com o epílogo do combo), pendências, acertos (créditos), os críticos (até 2 frases que valem por crítico; crítico sem frase válida não aparece).

### crítico ao vivo
- `window.claude.use('sample')` é pedido no carregamento só pra saber se o botão aparece; `sample()` só roda no clique (o consentimento vem aí).
- prompt: instruções, a régua dos 5 critérios, a nota já calculada (pede pra não mudar), a soma por critério, temporadas, edições feitas (rótulo, cena, tipo, prévia), combos, marcas, pendências e créditos que valem, e o pedido: 3 parágrafos curtos, pt-br, minúsculas, sem travessão, sem markdown, voz de crítica de jornal. `modelTier:'default'`.
- streaming com `onText({text})` (texto inteiro, atribuído) em `textContent`. no fim, o código ainda passa pra minúsculas e troca travessão por vírgula.
- `not_granted`: o botão some, mensagem "o crítico ao vivo não foi liberado. ficam os críticos escritos.". `rate_limited`: mensagem "o crítico está sem tempo agora. tente mais tarde." e o botão fica desabilitado até recarregar (não repete). outro erro: mensagem e pode tentar de novo. `e.text` parcial é mostrado. tudo em try/catch.
- a última crítica fica guardada na memória da página enquanto o corte não muda (voltar à ilha e fechar de novo mostra a mesma, com "rodar de novo").

### persistência
- no mesmo esquema do progresso: `hawkins-prog` no localStorage e o doc `data/users/<id>/progresso` no db, chave nova `ilha: {ed, marcas, ts, on}`. `ed` é a lista de edições em ordem; as marcas são sempre refeitas a partir dela. no merge com o db vale a gravação de `ts` mais novo (não dá pra unir edições como se une conquistas).
- `on` guarda a tela aberta (`ilha` ou `fim`): recarregar volta pra ilha ou pra tela final da ilha. sair pro menu ou jogar a árvore limpa.

### crossover com a árvore
- um ramo pede marcas por qualquer um destes jeitos: `marcas: [x]` no ramo, `precisa: {marcas: [x], algum: [ids]}`, `precisa: [id, {marcas: [x]}]`, `quando: {marcas: [x]}` no ramo, ou `arvore: [{marca, ramo}]` no ilha.yaml. o ramo existe se pelo menos uma das marcas pedidas estiver ligada (como `precisa`, e como o comentário do arvore.yaml real descreve); se houver ids em precisa, vale a regra de sempre junto. a chave `fonte` das edições não aparece na tela.
- `buildTree` monta a árvore com as marcas ligadas: ramo com marca desligada não existe, nem o ramo que só dependia dele (`precisa` todo apontando pra ramos que sumiram). ids sumidos saem de `precisa`/`fechado_por` dos outros. sem marcas, a árvore é a de hoje (testado, abaixo).
- ramo aberto por marca: vira caminho escondido (`hid`), aparece também no modo normal mesmo se for `ousado`, e a etiqueta da opção é "caminho escondido, aberto pelo seu corte na ilha". na tela final, a mudança ganha o chip "aberto pelo seu corte na ilha". `canone: true` ignora marcas.
- `test()` (finais, conquistas, desafios, epílogos e as condições da ilha) entende `marcas: [x]` (aqui todas precisam estar ligadas, como `todos`) e, pra ilha, `edicoes_min`/`edicoes_max`.
- as marcas da árvore são as da ilha no momento: a árvore é refeita ao voltar pro menu e ao jogar com o corte. se o corte mudar no meio de uma partida da árvore, a escolha que deixou de existir e o que vinha depois somem da partida (`cleanPicks` + `fix`).
- "jogar a árvore com esse corte": partida nova no normal, sem desafio (pergunta antes se houver partida em andamento), com toast "seu corte abriu n caminhos na árvore".

### carregamento
- `ilha.yaml` é buscado junto com `arvore.yaml`. se faltar ou der erro de leitura/formato, o botão some e a árvore carrega igual. nesse caso as marcas salvas no progresso continuam valendo pros ramos de arvore.yaml que pedem marca (o mapa `arvore:` do ilha.yaml não, porque não carregou).
- quando o arquivo falta, o navegador registra um "404" no console. é do fetch, não é erro do código.

## como testei
servidor `python3 -m http.server 8793` em `/tmp/rev/site` (iniciado por mim e encerrado no fim). pra não sobrescrever o que já estava lá, usei subpastas: `fx/` (meu html + fixtures), `noil/` (meu html e o `base.html` com o arvore.yaml de hoje, sem ilha.yaml) e `real/` (os yaml reais). playwright com chrome, 390x844 com toque. scripts e screenshots em `/tmp/ilhac/` (`t1.py`…`t5.py`, `shots/`).
- **t1 (ilha inteira, fixture):** aplicar (orçamento 12→8), incompatível (hopper × exército), versão com origem, consequência em outra cena (toast + borda + piscar), precisa (kali treina só depois da kali), combo (toast, 3 de volta), falta de orçamento ("custa 3, sobra 1"), troca de aba com a cena de 1986 ainda acesa, recarregar no meio (volta pra ilha com 4 edições), desfazer em cascata com confirmação e "combo desfeito", fechar (nota 7: 5 +2 +2 +1 −2 −1), seções, recarregar na tela final, voltar à ilha, jogar a árvore com o corte: normal, toast "seu corte abriu 2 caminhos", em 1986 aparece "a kali chega a hawkins…" com "caminho escondido, aberto pelo seu corte na ilha", e o ramo de 1987 que depende dele também aparece; tela final com o chip. zero erros, `scrollWidth` 390.
- **t2 (árvore sem marcas):** joga normal, doideira e básico duas vezes (primeira e segunda opção livre), com mapa, salvar fita, ver fita e menu, em três páginas: `base.html` (o html antes desta rodada), o meu sem ilha.yaml e o meu com a fixture e nenhuma marca (arvore.yaml com os 3 ramos extras). opções de cada escolha, peso, cartões, final, veredito e estatísticas idênticos entre as três (o básico tem sorteio e ficou fora da comparação, mas rodou sem erro). a única diferença é o botão da ilha aparecer quando há ilha.yaml.
- **t3 (crítico):** mock com streaming (o texto chega por partes, minúsculas, travessão vira vírgula, nenhum elemento html criado), `modelTier: default`, nenhuma chamada antes do clique; mock que rejeita com `not_granted` (botão some e continua sumido ao voltar) e com `rate_limited` (mensagem, botão desabilitado, segundo clique não chama de novo).
- **t4:** db mockado com leitura lenta (800 ms) e progresso remoto mais novo: as 2 edições do db aparecem; aplicar grava `ilha` no doc. streaming lento conferido no meio ("um dois três", `aria-busy`). desktop 1280 com movimento reduzido e só teclado: tab até a cena, enter abre, tab vai pro aplicar, enter aplica e o foco fica no "desfazer" da mesma edição.
- **t5 (arquivos reais, `/tmp/ilha/ilha.yaml` de 115 kB e `arvore.yaml` com os 6 ramos `precisa: {marcas: [...]}`):** exército (sobra 11, 13 cenas por consequência), grávidas (4), kali fecha o combo "o programa volta em 1985" (sobra 6), billy e max (2), morte da karen trancada por orçamento, pazes × pazes cedo trancada por incompatibilidade (e orçamento), recarregar no meio (volta com 5 edições), fechar (nota 10), seções, crítico mockado (prompt conferido), jogar com o corte: toast "3 caminhos", aparecem "o hopper está preso em nevada", "as grávidas saem da base" e "a el vai buscar a kali" com a etiqueta. zero erros, `scrollWidth` 390.
- **t2 com o arvore.yaml real e o ilha.yaml real, sem marcas:** os 3 modos, duas vezes, comparados com `base.html` + o arvore.yaml antigo: idênticos (opções, peso, cartões, final, veredito, estatísticas "x de 124").
- **aviso sobre os dados reais (não é do código):** com 5 edições (exército, grávidas, kali, billy e max, pazes) a nota já dá 10 de 10 (5 + 2 + 0 − 1 + 3 + 1). pode valer rever o equilíbrio de pesos.
- sintaxe: `node /tmp/wt/syntax.js /tmp/ilha/arvore.html` (new Function no último script): ok.

## o que ficou de fora
- uma temporada fechada não trava nada: "fechar a temporada" é a tela de resultado de todas as temporadas do ilha.yaml juntas, com um orçamento só. se vierem várias temporadas com orçamentos ou fechamentos separados, isso precisa de contrato.
- a fita salva da árvore não grava as marcas. uma fita de partida com corte, vista depois sem o corte, perde a escolha que dependia dele.
- `edicoes_min`/`edicoes_max` são extras meus; o contrato não pede.
- a nota não anima (a da árvore conta de 0 até o peso).
- o crítico ao vivo não foi testado com o `sample` de verdade, só com mocks no formato da documentação (`onText({text})` com o texto inteiro, rejeição `{code, message, text?}`).

## capabilities do artifact
- `db` (já usado: progresso, fitas e agora a ilha)
- `user` (já usado: id do usuário pro caminho no db)
- `downloads` (já usado: salvar o cartão do final)
- `sample` (novo: crítico ao vivo). declarar `{"sample": {}}` junto com as outras antes de publicar esta versão.
