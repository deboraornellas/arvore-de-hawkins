# árvore de hawkins: relatório de jogo, crítica e próximas etapas

## como testei

- servidor em 8790 com cópias novas de `/home/claude/arvore.html` e `arvore.yaml`. nada em `/home/claude` foi editado.
- chrome headless via playwright, 390x844 com toque. no fim, uma passada em 1280x800 com teclado.
- partidas, todas no mesmo perfil pra ver o que muda pra quem volta:
  1. prova, primeira vez: barb viva, barb testemunha, hopper morre, eddie vive, cidade caça o eddie, el volta. final "procura-se".
  2. normal, com desafio aceito, desfazer, recarregar no meio e continuar. final "a série do will".
  3. doideira: will não volta, luzes, hopper conta tudo, kali vive, dustin morre. final "quatro anos depois".
  4. doideira com desafio, cancelada em 1984 pela pausa.
  5. prova só com o que a série fez; normal até 1986 e volta pelo mapa.
  6. perfil novo: doideira no desktop pelo teclado (final "a cidade avisada") e prova com "o will não volta".
- também: sobre, conquistas, "a série", fitas (salvar, comparar, ver), mapa "esta partida" e "todas", lanterna.
- nenhum erro de js no console em nenhuma partida.
- simulação à parte (60 mil partidas aleatórias por modo, `/tmp/fable3/an.py`) pra medir finais e peso.
- limite do ambiente: a fonte gochi hand não carrega aqui, então a etiqueta das fitas sai em serifa. não conto isso como problema do jogo.

arquivos: scripts `/tmp/fable3/lib.py`, `r1.py` a `r6.py`; tudo que apareceu na tela em `/tmp/fable3/log1.txt`, `log2.txt`, `log3.txt`, `log6.txt`; imagens em `/tmp/fable3/shots/`.

números da árvore: 20 pontos de virada, 107 caminhos, 51 escondidos (18 fora dos ousados), 45 ousados, 20 finais, 19 conquistas, 6 desafios. peso da série: 19.

---

## 1. como jogadora

### o que dá vontade de continuar

- **o caminho escondido que se explica.** o melhor momento da primeira partida foi a segunda tela da prova: escolhi "procurar a barb" e em 1984 apareceu "a barb conta o que viu", com a linha amarela "caminho escondido, aberto porque em 1983 você escolheu: procurar a barb". ali eu entendi o jogo inteiro sem tutorial.
- **a última tela quando a rota foi longe.** na doideira, "como termina" chegou com 10 opções, 5 delas escondidas e cada uma dizendo de onde veio ("aberto porque em 1984 você escolheu: a joyce fala com ele pelas luzes"). é a recompensa mais clara do jogo. no normal aconteceu igual: 9 opções, 5 escondidas.
- **a rota das luzes.** will não volta, a joyce fala pelas luzes, as luzes avisam a max, o will guia por dentro, o will volta pra casa. é uma história com começo, meio e fim, e o epílogo fecha: "o will entra pela porta da frente em 1987. o quarto está como ele deixou. a bicicleta ficou pequena." foi a única partida em que eu quis ler tudo.
- **lápides e ecos.** "bob newby. escapou uma vez e ficou do lado da máquina na segunda." e "o bob ganhou um ano. gastou do lado da máquina, pra que o hopper voltasse pra casa." são as frases que eu lembraria depois.
- **o rádio.** "rádio: 3 caminhos escondidos abriram / alguma coisa mudou em 1986, no fim. câmbio." funciona como promessa. os cartões de temporada com "17 te esperam mais à frente" também.
- **a conquista que nomeia o que eu fiz**: "a culpa mudou de dono · salvou o billy e viu o vecna ir atrás dele."

### onde perdeu a graça

- **o modo normal vira liga/desliga.** em 12 das 17 telas que joguei no normal havia só duas opções: a da série e uma alternativa ("bob morre / bob escapa", "alexei morre / alexei escapa", "o triângulo continua / sem triângulo"). lá pela sexta eu parei de abrir a prévia da opção da série.
- **o peso não me disse nada.** minhas três partidas completas deram 19, 24 e 21, contra 19 da série. na primeira eu matei o hopper e salvei a barb e o eddie e a tela disse "19 de peso. a série pesava 19. pesa mais ou menos o mesmo que a série." é o número maior da tela final e não distingue as partidas.
- **o veredito desmente a partida.** depois de 17 mudanças, com o will quatro anos no mundo invertido e o dustin morto: "pesa um pouco mais que a série. ainda é a mesma história." a mesma frase apareceu depois de eu matar a nancy em 1983 e cancelar.
- **a tela final é comprida demais.** de 6 a 10 telas de celular (prova: 5289 px; doideira: 8631 px). "jogar de novo" fica a umas 4,5 telas do topo na prova, depois de recapitulação, lápides e painel. abaixo dos botões ainda vêm gráfico, a rota inteira de novo e conquistas, que quase ninguém vai ver.
- **a grade de 107 interrogações.** "está escuro aqui. passe o dedo pra iluminar." eu passei, acendi a luz, e eram 107 quadrados com "?". não dá pra tocar em nenhum nem saber de que ano é. depois da primeira vez não voltei a olhar.
- **o mapa "todas".** depois de uma partida é uma lista de caixas "nunca escolhido". só começa a dizer alguma coisa depois de três ou quatro partidas.

### onde fiquei confusa

- **"faltam 101 caminhos escondidos."** (tela final da primeira prova, `shots/p1-disc.png`.) eu tinha acabado de ver cartões dizendo "caminhos escondidos: 1 te esperam mais à frente". de onde saíram 101? detalhe na seção 3, bug 1.
- **peso que não bate com o que a opção diz.** "procurar a barb" mostra "peso ●○○", igual a "procurar o will", em que a barb morre. salvei alguém e o peso ficou o mesmo. "bob morre" pesa 1 e "eddie aparece e morre" pesa 2.
- **na prova, o peso pula sozinho.** fiz uma escolha e o hud foi de 0 pra 4; fiz a terceira e foi de 5 pra 15. são as linhas que o jogo preenche sozinho, mas ninguém avisa.
- **a prévia promete o que a prova não entrega.** em "procurar a barb": "abre um caminho escondido em 1984 · um caminho escondido em 1986 · um caminho escondido no confronto". na prova só existe o de 1984. o cartão seguinte diz "1 te esperam".
- **"aberto por escolhas suas".** "steve morre salvando o dustin" apareceu assim no normal. qual escolha? (era o jonathan no lugar do eddie; não vejo a ligação.) "os byers ficam em hawkins" e "a el morre, e todo mundo vê" também. quando o jogo diz a causa é o melhor dele; quando esconde, parece sorteio.
- **"cânone · nunca escolhido"** embaixo de "procurar o will" na segunda partida. tecnicamente verdade, mas lido junto parece erro. e no mapa "todas" a mesma partida mostra "expulsar com calor ×1", que na lista de opções está como "nunca escolhido".
- **a tela "starcourt".** o contexto fala do portal embaixo do shopping e as opções são "hopper volta da rússia / hopper morre de verdade". em 1985 ele ainda não foi pra rússia. a pergunta da tela não está escrita em lugar nenhum.
- **"a noite da busca" com 5 opções** que não respondem à mesma pergunta: duas são o que fazer ("procurar o will", "procurar a barb"), duas são desfechos ("o will não volta", "a nancy morre no lugar da barb") e uma é sobre outra noite ("a el é recapturada").
- **a história se contradiz quando a rota muda o mapa.** escolhi "os byers ficam em hawkins" ("ninguém vai pra califórnia nem pra rússia") e as telas seguintes disseram: "a nancy está entre o jonathan, que mora longe", "resolvem o namoro à distância", "na van, de volta pra hawkins, o will carrega um segredo", e "com o grupo da califórnia de volta a hawkins, o jonathan ocupa o lugar do eddie".
- **"cancelar a série"** na pausa, ao lado de "reiniciar" e "menu (guarda a partida)". só descobri que é um final de verdade, com conquista, porque fui testar.
- **elenco cortado.** no celular aparecem 7 de 17 rostos (barb até alexei) e nada indica que a fileira rola. quando o steve e o jonathan morreram eu não vi ninguém ser riscado.

---

## 2. como crítica

### escrita

**duas vozes no mesmo jogo.** os caminhos mais novos falam de dentro de hawkins: "na parede da casa dos byers ficam os furos dos pregos", "tem lista de voluntário, abrigo na escola e gente armada na varanda". os mais antigos falam de fora, como quem comenta a série:

- "os núcleos passam a temporada inteira separados, cada um num lugar, e só se juntam no fim."
- "a nancy fica entre o jonathan e o steve, e isso ocupa espaço até a última temporada."
- "a el no centro do confronto final, como em quase toda temporada."
- "some na explosão da máquina [...] a morte é desfeita."
- "o mesmo destino, só que ela volta alguns episódios antes".
- "o pai do mike, o adulto mais alheio de todos, morre."
- rótulos: "o jonathan no papel do eddie", "eddie aparece e morre", "o resgate dura a temporada".
- contexto: "a kali [...] pode voltar pra reta final." ("reta final" aparece mais de dez vezes no yaml.)

as duas vozes servem, porque o jogo é sobre reescrever uma série. o problema é a troca de uma tela pra outra. eu escolheria a de dentro pras descrições e ecos e deixaria a de fora só na linha "na série: ...".

**frases que não ficam de pé sozinhas** (o eco aparece no cartão e no fim, longe da descrição):

- "termina mandando em hawkins inteira." (eco de "o laboratório cuida da cerca": sem sujeito.)
- "a ligação com aquele lugar nunca mais afrouxa." (eco de "o will volta um ano depois": de quem, com que lugar?)
- "a barb passa os anos seguintes num lugar que era dela." (eco de "a nancy morre no lugar da barb": "dela" lê como da barb.)
- "ele sempre quis levar a joyce e os meninos pro maine. vai sozinho." (descrição inteira de "o bob vai embora de hawkins": não diz quem religa a energia nem por que ele vai. e na rota sem o will, "os meninos" está errado.)

**rótulos desiguais na mesma tela**: "bob morre / bob escapa / o bob vai embora de hawkins"; "hopper volta da rússia / hopper morre de verdade / o hopper sai a tempo"; "eddie sobrevive / o eddie morre e a cidade sabe por quê". os antigos não têm artigo, os novos têm.

**jargão.** "cânone" está em toda opção e só é explicado no "sobre" e dentro da prévia ("cânone · é o que a série fez"). "a série" no lugar resolveria. "peso" é explicado uma vez ("o quanto a sua história machuca") e some depois da primeira partida. "quem morre" em vermelho ao lado do título ("bob quem morre") lê como parte do nome. "consequência" na recapitulação não é explicada. "fitas" no menu, "salvas" na tela final, "suas fitas" na tela: três nomes pra mesma coisa.

**texto que soa a sistema**: "nesta temporada você mudou 1 coisa.", "você fez 6 escolhas inéditas.", "0 te esperam mais à frente" (com zero, a frase vira anticlímax; apareceu no segundo cartão da primeira partida).

**o que está bom e eu não mexeria**: epitáfios, epílogos dos finais novos, os toasts de rádio, os nomes das conquistas. não achei travessão, exclamação nem elogio.

### estrutura da árvore

- **o final com nome quase sempre é decidido pela última escolha.** "o sinal", "quatro anos depois", "irmãs", "as luzes de natal", "a série do will" dependem de um único caminho da última tela. na minha doideira, o hopper contar tudo em 1984, a kali viva e o dustin morto não entraram no epílogo. o epílogo é bom e fala de 5% da partida.
- **finais por modo** (simulação aleatória): no normal, 8 dos 20 finais não aparecem nunca e dois ("o irmão" 23%, "outra hawkins" 21%) somam quase metade. na prova, "o irmão" e "quase a série" dão 14% cada. na doideira a distribuição é boa (o mais comum, "terra arrasada", 15%). "outra hawkins" é o final genérico e sai em 11% a 21% das partidas com o epílogo "a sua hawkins paga mais caro que a da tv", que nem sempre é verdade (vale também pra peso 22).
- **peso não mede o que a jogadora sente.** a média aleatória é 20,6 no normal e 23,8 na doideira, contra 19. como salvar alguém vale 0 ou 1 e a série já cobra 1 ou 2 por linha, quase toda rota cai entre 17 e 24. o desafio "peso 25 ou 26" e a conquista "peso 28 ou mais" dependem de um número que a jogadora não consegue prever.
- **escolhas que não importam adiante**: "sem triângulo", "o will se assume na van", "o resgate no começo", "a van corre perigo", "o ted wheeler morre", "a max dá o golpe" não abrem nem fecham nada. cinco delas são o grosso do meio de 1986 no normal.
- **gatilhos sem lógica visível**: "steve morre salvando o dustin" precisa de eddie vivo, jonathan no lugar dele ou eddie na cela. "a el morre, e todo mundo vê" precisa de qualquer uma de dez mortes. por isso o jogo cai em "aberto por escolhas suas".
- **os modos se diferenciam pouco onde deviam e muito onde não deviam.**
  - prova mostra os caminhos ousados (a primeira tela tem as mesmas 5 opções da doideira). o cartão do modo não diz isso, e a descrição que recebi diz que ousado é só da doideira.
  - normal e doideira têm quase o mesmo tamanho (17 e 18 escolhas em média). a diferença é largura por tela, não duração. "uns 20 pontos de virada" no cartão do normal promete mais do que entrega (16 a 19; "o laboratório" some porque só sobra uma opção).
  - na prova, a rota grande é decidida pelo jogo (bug 2).

### ritmo

- tela de escolha: o hud ocupa metade da primeira dobra no celular (ano, botões, elenco, barra de progresso, ajuda do peso, barra do peso). na primeira tela só 3 das 5 opções aparecem sem rolar (`shots/p1-s01-first.png`).
- tocar pra ver e depois "escolher" é bom nas telas grandes e é atrito nas binárias.
- cartão de temporada a cada 3 a 5 escolhas no normal: bom. na prova há um cartão depois de cada escolha: 6 escolhas, 5 cartões.
- a animação do fim é lenta mas tem "pular".

### rejogabilidade

- o que puxa de volta: finais "???" (1 de 20 depois da primeira), o rádio, e ter visto opções trancadas com motivo ("fechado por: hopper morre de verdade").
- depois de 3 partidas completas e uma cancelada: 40 de 107 caminhos, 3 de 20 finais, 18 dos 51 escondidos, 11 de 19 conquistas. as conquistas se esgotam antes do conteúdo; os finais e caminhos, muito depois.
- a meta de 40 a 50 escondidos sem descobrir depois da primeira partida **está cumprida** (ficaram 49 de 51 na minha prova), mas a tela diz 101.
- "explorador do mundo invertido" pede os 107, inclusive cada opção da série. isso é pelo menos uma partida inteira só de cânone, que é a partida mais sem graça que existe. "fita original" pede o mesmo e não vale na prova.
- os desafios são sorteados sem olhar o que já fiz (recebi "no máximo duas lápides" duas vezes) e não apontam pra conteúdo novo.
- a tela de conquistas mostra a descrição de todas desde o começo, com o nome escondido: "???? · deixou o laboratório levar a el e viu a kali tirar ela de lá." funciona como lista de pistas, e eu gostei. só é incoerente com o resto do jogo esconder tudo em "???".

---

## 3. bugs e problemas de ux

### bugs

1. **"faltam N caminhos escondidos" conta todos os caminhos, não os escondidos.**
   passos: primeira partida na prova, chegar ao fim, rolar até "o que ainda está escondido".
   vejo: "você fez 6 escolhas inéditas. faltam 101 caminhos escondidos." (107 menos 6.) o real era 49 de 51. no desktop, primeira doideira: "faltam 90". em "a série", antes de jogar: "faltam 107 caminhos escondidos".
   causa: `discPanel` usa `st.n-st.a` (todos os ids). imagem: `shots/p1-disc.png`, `shots/k-disc.png`.

2. **na prova, o jogo escolhe sozinho entre caminhos grandes e depois diz que nada mudou.**
   passos: perfil novo, prova, "o will não volta", depois só opções da série, "as luzes apagam" no fim.
   vejo: os cartões de 1984, 1985, 1986 e 1987 dizem "nesta temporada tudo seguiu a série." na tela final aparecem três linhas "consequência": "a joyce fala com ele pelas luzes", "a joyce não vende a casa", "a conversa não acontece". o jogo pegou "luzes" em vez de "o will volta um ano depois" porque vem antes no yaml (`autoFill` usa `av[0]`). com "a el é recapturada" acontece o mesmo com "a kali tira a el do laboratório".
   também: o hud vai de peso 3 pra 7 sem explicação. log: `log6.txt`.

3. **a prévia lista abre/fecha de linhas que o modo não joga.**
   passos: prova, primeira tela, tocar em "a nancy morre no lugar da barb".
   vejo: "abre um caminho escondido em 1984 · [...] em 1986 · [...] em 1987 · [...] em 1987 · [...] no fim" e "fecha a gravação fecha o laboratório · o triângulo continua · sem triângulo". o triângulo não existe na prova. `peek` filtra por `inMode` mas não por linha jogada; o cartão filtra.

4. **o mapa mostra "???" de caminhos ousados no modo normal.**
   passos: normal, jogar até 1984, abrir o mapa.
   vejo: em "o will possuído", dois "???" (luzes e volta tarde), impossíveis no normal. o teste de escondido vem antes do teste de modo em `map()`. imagem: `shots/n-map-0.png`.

5. **título do mapa por baixo do botão no celular.** "mapa" fica coberto por "esta partida" em 390 px. mesma imagem.

6. **conquista dada na hora da escolha com texto de quem já viu o resultado.**
   passos: doideira, "a nancy morre no lugar da barb", depois "um pedaço fica no will" em 1984.
   vejo na hora: "conquista: o hóspede / deixou um pedaço do devorador no will e viu o que ele fez em 1985." cancelei em 1984 e fiquei com ela. o toast também entrega o que vem depois. vale pra "as luzes na parede", "o xerife falou", "justiça pra barb".
   parecido: "caminhos novos · escolheu três caminhos escondidos" saiu na prova com dois escolhidos por mim e um preenchido pelo jogo.

7. **recarregar no meio perde a contagem da partida.**
   passos: normal, 4 escolhas, recarregar, continuar até o fim.
   vejo: "você fez 13 escolhas inéditas" (foram 17). as conquistas de antes do recarregamento saem com "✓" em vez de "nova". `runNew` e `newAch` não são gravados.

8. **a fita vista conta diferente da partida jogada.**
   passos: salvar a prova 1, abrir em fitas, "ver".
   vejo: "você mudou 7 coisas na série." jogando, a mesma partida dizia 6. a linha "consequência" perde a marca e vira mudança minha.

9. **prova só com a série desbloqueia "quase a série" sem mostrar.**
   passos: prova, a opção da série nas 6 telas.
   vejo: título "o que a série fez", sem epílogo, e no painel de finais "quase a série" aceso como novo. a conquista "fita original" não vem (de propósito, pelo código), mas nada explica.

10. **"nunca escolhido" e o mapa "todas" discordam.** linhas preenchidas pelo jogo contam no "×1" do mapa e não contam em "nunca escolhido". imagem: `shots/n-endmapall-1.png`.

11. **"voltar a fita" conta escolhas que não fiz.** normal, 5 escolhas depois de "bob": "voltar pra 1984, bob, apaga 6 escolhas a partir dali." a sexta é "o laboratório", preenchida sozinha.

12. **recarregar na tela final perde o final.** se não salvei a fita, o menu volta com "jogar" e não há como rever a partida que acabou de terminar.

### ux

- elenco: 7 de 17 visíveis no celular, sem indicação de rolagem. no desktop o último ("el") fica cortado na borda.
- os toasts cobrem ano, mapa e pausa por 2,4 s, e dois empilhados (rádio e conquista) não dão tempo de ler. imagem: `shots/n-toast04.png`. um toast antigo ficou por cima da pausa: `shots/c-pause.png`.
- "um caminho escondido em 1984 · um caminho escondido em 1984 · um caminho escondido em 1984": devia ser "3 caminhos escondidos em 1984".
- "passe o dedo pra iluminar" aparece igual no desktop.
- na fita "peso 19 · igual à série" quebra em duas linhas por cima das bobinas. imagem: `shots/d-fitas-cmp.png`.
- o gráfico de comparação fica no fim da tela final, depois dos botões, e as linhas cinza não têm nome.
- a legenda do mapa é um parágrafo de 5 linhas antes da árvore.
- "desfazer a última escolha" fica abaixo de todas as opções; na tela de 10 opções é longe.

---

## 4. próximas etapas

### corrigir (em ordem)

1. **contagem do que falta na tela final.** é a frase que deveria vender a segunda partida e está errada (101 em vez de 49). mostrar duas contas separadas: escondidos (x de 51) e caminhos (y de 107). pequeno · código.
2. **prova: parar de escolher pela jogadora.** quando a opção da série fecha e sobra mais de uma, a linha tem que ser jogada, mesmo fora da lista da prova. o cartão de temporada tem que listar as consequências em vez de "tudo seguiu a série". a prévia só deve listar abre/fecha de linhas que o modo joga. decidir também se a prova mostra ousados e dizer isso no cartão do modo. médio · código, com uma decisão de dados no yaml.
3. **continuidade do texto nas rotas que mudam o mapa.** contextos e descrições fixos contradizem "os byers ficam em hawkins", "a joyce não vende a casa" e "o projeto nina é em hawkins" (califórnia, van, namoro à distância, "o grupo da califórnia de volta"). ou um campo de contexto alternativo por condição, ou reescrever neutro. é o que mais quebra a ilusão em quem joga a segunda vez. médio · texto e dados.
4. **veredito e peso.** tirar "ainda é a mesma história" e fazer o veredito olhar número de mudanças e de mortes além do peso. recalibrar o peso onde ele contradiz a opção (salvar a barb pesar igual a perdê-la) ou mostrar na prévia a diferença pra série ("mais leve que a série") em vez das bolinhas. pequeno pro veredito, médio pro peso · texto, dados.
5. **sempre dizer por que um caminho escondido abriu.** trocar "aberto por escolhas suas" pela escolha que valeu naquela rota, mesmo quando a lista de gatilhos é longa. juntar repetições na prévia ("3 caminhos escondidos em 1984"). rever os gatilhos sem lógica (steve, "a el morre"). pequeno · código; os gatilhos, dados.
6. **encurtar a tela final.** final, epílogo, lápides, o que falta e "jogar de novo" nas duas primeiras telas; recapitulação, rota e gráfico recolhidos. hoje o botão está a 4 ou mais telas do topo. médio · design e código.
7. **passada de texto.** ecos sem sujeito (laboratório cuida da cerca, will volta um ano depois, nancy morre), descrição do bob no maine, rótulos com e sem artigo, "cânone" por "a série", um nome só pra fitas, "0 te esperam mais à frente". escolher uma voz e reescrever os caminhos antigos que falam em "temporada", "episódios", "núcleos", "reta final". médio · texto.
8. **mapa e estado.** "???" de ousados no normal, título sobreposto, "todas" coerente com "nunca escolhido", gravar `runNew` e `newAch`, contagem da fita vista, conquistas com "viu" só quando a linha seguinte acontece, "quase a série" na prova. pequeno cada · código.

também, menores: elenco que mostra que rola (ou só quem está em risco na tela), toasts que não cobrem o hud e duram mais, texto da lanterna no desktop.

### ideias novas

1. **trocar a grade de "?" por pistas.** agrupar os quadrados por ano e deixar tocar: um caminho escondido que já apareceu trancado mostra o motivo ("precisava da barb viva"); os outros mostram só o ano. a jogadora sai da tela final com um plano pra próxima partida. médio · design e código.
2. **normal com menos telas de duas opções.** trazer pro normal os ousados que não reescrevem a série ("a kali vem pra hawkins", "o mike acha a cabana", "o bob vai embora de hawkins", "o hopper sai a tempo") ou pular as telas binárias que não abrem nada. hoje 12 de 17 telas são liga/desliga. pequeno · dados.
3. **epílogo que olha a rota.** uma ou duas frases a mais no final, tiradas dos ecos das mudanças mais pesadas, ou finais com mais de uma condição. hoje o nome do final é a última escolha. médio · dados e código.
4. **desafios que apontam pro que falta.** "abra um caminho que você nunca viu em 1986", "chegue a um final que ainda é ???". sorteio que evita repetir. pequeno · dados e código.
5. **jogar a partir de uma fita.** abrir uma fita salva e voltar a fita até um ano, como o mapa já faz na partida atual. deixa a terceira partida mais curta que a primeira. médio · código.
6. **prova que muda.** sortear, a cada prova, qual ponto de virada de cada temporada é jogado. hoje a prova é sempre as mesmas 6 telas. pequeno · código e dados.
7. **cartão pra compartilhar.** nome do final, epílogo, lápides e peso numa imagem. grande em relação ao resto · design e código.
