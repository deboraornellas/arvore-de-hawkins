# notas de dados: arvore.yaml

arquivo editado: `/tmp/w/arvore.yaml`. cópia do original: `/tmp/dados/antes.yaml` (igual a `/tmp/w/base.yaml`).
ferramentas: `/tmp/dados/arv.py` (regras do motor), `/tmp/dados/verifica.py` (verificador), `/tmp/dados/sim.py` (simulação), `/tmp/dados/nav.py` (navegador). saídas: `/tmp/dados/verifica.txt`, `antes.txt`, `depois.txt`.

números da árvore: 20 linhas, 124 ramos (eram 107), 52 ocultos (32 fora dos ousados; eram 18), 27 ousados (eram 45), 27 finais (eram 20), 19 conquistas, 13 desafios (eram 6), 33 epílogos de rota (campo novo). peso da série: 26 (era 19).

## o que mudou

### 1. continuidade
- **onde os byers moram** virou estado explícito da linha `grupo`. se o hopper está em casa (`bobchave`, `hopsai`, `owens85`), `div`, `junto`, `vanperigo`, `barbn` e `alerus` fecham, e sobram `ficam` e o ramo novo `joycevai` (a joyce se muda, a el fica com o hopper). todo ramo da linha agora diz na própria descrição quem se mudou.
- textos neutros no lugar dos que supunham a califórnia: contexto de `triangulo` ("a nancy namora o jonathan..."), `semtri` (sem "namoro à distância"), contexto de `willsai` (sem van), `wcedo` e `wtarde` (sem van), `edj` ("o jonathan está em hawkins em 1986", aberto só por `junto` ou `ficam`), `todos`, `ninahawk`.
- **starcourt**: o contexto agora faz a pergunta ("alguém tem que ficar do lado da máquina"). os rótulos falam de 1985: "o hopper some na explosão", "o hopper morre na explosão".
- **bob no maine**: a descrição diz quem religa a energia e por que ele vai. sem "os meninos", que errava na rota sem o will.
- **rússia**: `rusx` deixa de ser oculto e fica trancado por `volta`. `rusl` fecha na rota das luzes (a joyce não larga a casa por um ano).
- outras contradições achadas na varredura e corrigidas:
  - contexto de `chicago` dizia que a el passou o ano na cabana (falso com `elpresa`).
  - contexto de `laboratorio` citava a nancy (falso com `nancym`).
  - contexto de `billy` dizia que o hospedeiro era o billy (falso com `hospedeiro`); a linha chama "o hospedeiro".
  - contexto de `vecna` dizia que a max era a próxima (falso com `bilalvo`).
  - contexto de `eddie` dizia que ele era o suspeito (falso com `edheroi`); `edm` fecha com `hopconta`.
  - na rota das luzes, o fim deixava o will sem destino: `sacr`, `elmorre`, `elvolta`, `reco`, `hopsabe`, `elfinge` e `irmas` fecham com `luzes`; sobram `willcasa`, `luzesfim` e o novo `ambos`.
  - o final "hawkins sem o will" valia pra rota em que ele volta em 1984: virou "um ano a menos", com `voltatarde`.
  - `hopsabe` e `elfinge` fecham com qualquer morte do hopper (`hmorre`, `rusf`, `hop87`).
  - epílogo de "hawkins sabe" não fala mais em laboratório virar museu (falso com `lababerto`).

### 2. uma voz só
- descrições, ecos, contextos, epitáfios e epílogos reescritos de dentro de hawkins. saíram "temporada", "episódios", "núcleos", "reta final", "como na série", "a morte é desfeita", "a da tv", "no papel do eddie". o verificador barra essas palavras.
- ecos com sujeito: `owensquar`, `voltatarde`, `nancym`, `lababerto`.
- só conquistas e desafios falam com a jogadora e dizem "a série".

### 3. rótulos
- todo texto de opção é frase com sujeito e artigo ("o bob morre", "a kali volta e morre", "o grupo expulsa a coisa com calor").
- não sobrou "cânone" em texto de tela. `fonte: canone` e `canone: true` continuam como chaves de dado.
- títulos de finais: "a série do will" virou "a história do will"; "quase a série" virou "quase igual".

### 4. peso
critério novo no cabeçalho, um só: 0 ninguém paga; 1 custo pequeno; 2 morre alguém de fora do núcleo, ou alguém do núcleo fica preso, em coma, possuído ou sumido; 3 alguém do núcleo morre ou se perde, ou dois custos de 2 juntos. a regra antiga "morte de quem foi escrito pra morrer vale 1" saiu. "todo mundo procura o will" pesa 2 e "a nancy volta pra buscar a barb" pesa 1. valores continuam inteiros de 0 a 3 porque o html desenha três bolinhas.

### 5. gatilhos
todo oculto tem `precisa` com 1 ou 2 ids (o verificador barra mais que isso).
- `stevem` deixou de ser oculto: fica sempre aberto na linha do steve.
- `elmorre` deixou de ser oculto: sempre aberto, menos na rota das luzes.
- `ficam` e `rusx` deixaram de ser ocultos: ficam visíveis e trancados por `fechado_por` ("fechado por: o hopper some na explosão").
- `edj`: `[junto, ficam]`. `todos`: `[junto, ficam]`. `edxerife`: `[ficam, rusc]`. `arma`: `[espiao, voltatarde]` (saíram `barb` e `willsolto`). `karen`: `[nancym, karensabe]`.

### 6. normal menos binário
- deixaram de ser ousados: `kalivem`, `mikeacha`, `bobmaine`, `bobvolta87`, `hopsai`, `lababerto`, `owens85`, `aleowens`, `ninahawk`, `owensquar`, `barbfala`, `sauna`, `edxerife`, `kalivive`, `irmas`, `cidadeluta`, `lucasgolpe`, `bilfim`, `karen`.
- ramos novos: `karensabe` (1983), `limpo` (1984), `bilmax` e `alepreso` (1985), `joycevai`, `rusf`, `aleprisao`, `maxacorda`, `maxpassa`, `nancysteve`, `wjon` (1986), `vazia`, `steveferido`, `edsalva`, `hop87` (1987), `cego` (confronto), `ambos` (fim, ousado).
- continuam só na doideira: `willnao`, `nancym`, `elpresa`, `hopconta`, `hospedeiro`, `joycem`, `dustm` e o que depende deles.
- telas jogadas no normal com só duas saídas: 68% antes, 11% depois.

### 7. finais
- ordem nova: primeiro os que olham a partida inteira (`ninguem`, `arrasada` por número de lápides), depois rotas ousadas, depois combinações de anos diferentes, depois ramo único, depois reserva.
- finais novos: `verao`, `testemunha`, `casa`, `cela`, `maxfim`, `leve`, `pesada`.
- `pacto`, `governo`, `procurase`, `irmao`, `orfa` ganharam segunda condição. `outra` perdeu o epílogo que dizia que hawkins paga mais caro.

### 10. desafios novos
`maine`, `russo`, `delegacia`, `cerca`, `duasirmas`, `maecontada`, `semalarme`. todos cabem no normal e apontam pra um oculto ou final sem dizer o nome. `faixa` e `abaixo` foram refeitos pro peso novo.

### conquistas
`hospede` leva `apos: billy`. `arrasada` pede peso 34. `metade` pede 62 caminhos.

## distribuições (60 mil partidas aleatórias por modo)

### peso
| | série | média | desvio | p5 a p95 | mín a máx visto | dentro de [série-2, série+5] |
|---|---|---|---|---|---|---|
| normal antes | 19 | 20,6 | 3,2 | 15 a 26 | 10 a 33 | 79% |
| normal depois | 26 | 21,9 | 3,7 | 16 a 28 | 8 a 37 | 34% |
| doideira antes | 19 | 23,8 | 4,0 | 17 a 30 | 9 a 39 | 54% |
| doideira depois | 26 | 24,1 | 4,0 | 17 a 31 | 7 a 43 | 53% |
| prova antes | 19 | 20,7 | 2,7 | 16 a 25 | 14 a 29 | 86% |
| prova depois | 26 | 26,1 | 2,8 | 21 a 31 | 15 a 36 | 79% |

partidas com intenção (em cada tela, 75% de chance da saída mais leve ou da mais pesada):
| | faixa possível | salvadora, média | cruel, média | distância |
|---|---|---|---|---|
| normal antes | 8 a 34 | 11,2 | 28,7 | 17,6 |
| normal depois | 5 a 40 | 9,1 | 33,4 | 24,4 |
| doideira antes | 7 a 41 | 11,7 | 35,1 | 23,4 |
| doideira depois | 5 a 43 | 9,5 | 35,5 | 26,0 |

leitura honesta: o desvio de partida aleatória quase não mudou (3,2 pra 3,7 no normal). o que mudou é a posição da série e a faixa: salvar muita gente cai 17 abaixo da série (antes, 8), e 83% das partidas aleatórias do normal ficam abaixo dela (antes, 26%). pra cima a folga é menor (cruel fica 7 acima no normal), porque a série já cobra 2 em nove linhas e o teto por linha é 3. a partida 1 da crítica (barb viva, hopper morto, eddie vivo) dava 19 contra 19 e agora dá 22 contra 26.

### finais
| | antes | depois |
|---|---|---|
| normal, finais que nunca saem | 8 de 20 | 6 de 27 (os de rota ousada) mais a fita |
| normal, dois mais comuns | o irmão 23,2% + outra hawkins 20,9% = 44% | o irmão 15,9% + outra hawkins 13,8% = 30% |
| doideira, mais comum | terra arrasada 14,8% | o irmão 12,4% |
| prova, mais comum | o irmão 15,7% | outra hawkins 19,2% |

normal depois: irmao 15,9 · outra 13,8 · orfa 11,7 · pacto 11,6 · maxfim 6,5 · leve 6,3 · procurase 5,7 · testemunha 5,3 · casa 4,7 · governo 3,8 · kas 3,1 · sinal 2,7 · cela 2,4 · seriewill 2,2 · sabe 2,1 · arrasada 0,9 · irmas 0,8 · pesada 0,2 · ninguem 0,1.
doideira depois: irmao 12,4 · outra 10,7 · verao 10,2 · pacto 7,1 · orfa 6,9 · maxfim 5,8 · volta 4,4 · amiga 3,9 · luzes 3,6 · casa 3,5 · kas 3,5 · procurase 3,4 · sinal 2,8 · cela 2,8 · avisada 2,6 · leve 2,5 · governo 2,4 · semwill 2,2 · sabe 2,1 · testemunha 2,1 · seriewill 2,0 · arrasada 1,4 · pesada 0,9 · irmas 0,7.
lista completa, com a prova, em `/tmp/dados/depois.txt` e `antes.txt`.

### largura das telas e epílogos
- normal: 2 saídas 11%, 3 saídas 51%, 4 ou mais 38% (antes 68%, 17%, 15%).
- epílogos de rota que valem por partida: 3,0 no normal, 2,6 na doideira, 0,9 na prova. partidas sem nenhum: 3%, 5% e 32%.

## campos novos

### `epilogos` (topo do arquivo)
```yaml
epilogos:
  - id: barbsteve
    quando: {todos: [barb, stevem]}
    texto: "a barb quase morreu na piscina do steve em 1983. em 1987 ela está no enterro dele."
```
33 itens, do mais específico pro mais geral, porque o código mostra os 3 primeiros que valem. `quando` usa o formato de sempre.

### `prova: true` como candidata
candidatas por ano: 1983 `busca`; 1984 `possuido`, `chicago`, `bob`, `laboratorio`; 1985 `starcourt`, `billy`, `alexei`; 1986 `grupo`, `vecna`, `eddie`; 1987 `hawkins`, `steve`, `adultos`; `fim` sempre. são 108 sorteios. `russia`, `triangulo`, `willsai`, `kali` e `confronto` ficaram de fora porque dependem da linha anterior.

### `apos: <id de linha>`
usado em `hospede`: `quando: {todos: [hospedeiro], apos: billy}`. documentado no cabeçalho.

## validação
- `python3 /tmp/dados/verifica.py /tmp/w/arvore.yaml`: 0 erros. confere estrutura, ids, ordem dos portões, gatilho de 1 ou 2 ids em todo oculto, texto proibido, minúsculas e rótulo com artigo.
- travas: exploração exata por estado (109 mil estados no normal, 314 mil na doideira) e os 108 sorteios da prova, com e sem ramos ousados. nenhuma linha fica sem saída.
- alcance: os 124 ramos são alcançáveis (97 no normal, todos os não ousados). todos os finais, conquistas, desafios e epílogos são alcançáveis em pelo menos um modo; os 13 desafios, no normal.
- navegador (porta 8792, html novo): 5 partidas por modo, sem erro de js. epílogos de rota, `apos` e o sorteio da prova aparecem funcionando. servidor encerrado.

## o que não deu pra fazer, e avisos
- **peso de partida aleatória continua estreito.** o desvio subiu pouco. espalhar mais exigiria escala maior que 0 a 3, que o html não aceita hoje (`'○'.repeat(3-o.r)` quebra com 4).
- **6 finais continuam fora do normal** (`luzes`, `volta`, `verao`, `avisada`, `amiga`, `semwill`): nascem de ramos ousados grandes. a fita também não sai em partida aleatória.
- **prova:** `ninguem`, `avisada`, `seriewill`, `irmas`, `maxfim` e `kas` não saem na prova, porque dependem do confronto ou de muitas escolhas. "outra hawkins" é 19% lá.
- **prova, linha sorteada com uma saída só:** acontece com `grupo` na rota das luzes (sobra só `casaluzes`). a linha vira consequência e aquele ano fica sem escolha.
- o verificador lista `perto` como fora do normal: é limite da busca aleatória, que muda coisas demais. o final sai com até 4 mudanças e peso de 23 a 29.
- `fonte: claude` continua no arquivo: o html só aceita os cinco valores e não mostra esse campo.
- textos do html que citam números antigos (19, 107 caminhos, 51 escondidos) não foram conferidos por mim. no teste, peso e veredito saíram calculados certo.
- os ramos novos são invenção minha, sem fonte de fãs ou crítica. vale uma leitura de quem conhece a série, principalmente `karensabe`, `limpo`/`cego`, `bilmax`/`maxpassa` e `rusf`.
- `limpo` fecha `bilv` (sem o alarme do will, o grupo chega tarde ao billy). é a ligação mais fraca que criei.
