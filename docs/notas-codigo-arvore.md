# árvore de hawkins: notas do código (rodada fable 3)

arquivo: `/tmp/w/arvore.html`. só eu editei esse arquivo. não mexi no `/tmp/w/arvore.yaml`.

## o que mudou

### critério único: "escolhido" = escolhido pela jogadora
- `found`, `runNew`, `cnt` (mapa "todas"), a contagem de mudanças, `ocultos` (conquistas "caminhos novos" e "efeito dominó") e "voltar a fita" contam só as escolhas da jogadora. as linhas que o jogo preenche (`autoRows`) aparecem marcadas como "consequência".
- `countRun` não conta linha automática. ganhou um contador `runs` (partidas) no progresso, pro texto do mapa "todas".

### bugs da seção 3
1. **o que falta**: a seção "o que ainda está escondido" mostra "escondidos x de N · caminhos y de M" só com ramos possíveis no modo jogado (`possibleM`: modo, linha e pelo menos um gatilho alcançável no modo, recursivo). na prova entram as linhas candidatas, a linha `fim` e as linhas cuja opção da série pode ser fechada.
2. **prova**:
   - `autoFill`: se a opção da série de uma linha não jogada fechou e sobram duas ou mais saídas, a linha passa a ser jogada. se sobra uma, ela entra como consequência.
   - o cartão de temporada lista as consequências ("nesta temporada você mudou 1 coisa e 2 coisas mudaram por consequência.").
   - a prévia (`effList`) só lista abre/fecha de ramos do modo, em linhas que o modo mostra. na prova isso quer dizer: linha sorteada, ou linha cuja opção da série é fechada por essa escolha.
3. **mapa**: o teste de modo vem antes do teste de escondido, então o normal não mostra os "???" dos ramos ousados. na prova, os "???" de linhas não jogadas também não aparecem.
4. **título do mapa**: o cabeçalho quebra a linha (`.mhead`) e os botões "esta partida / todas" ficam numa linha só deles. em 390 px nada se sobrepõe (medido).
5. **conquistas**: `achReady` só avalia uma conquista quando as linhas de `todos`, `nenhum` e `algum` já passaram (no `algum`, basta um id escolhido numa linha que já passou). no meio da partida, condições que ainda podem mudar (`tensao_max`, `mortos_max`, `mudancas_max`, `abaixo_canone`, `completa`, `canone`, `cancelada`) esperam o fim. ao cancelar vale a mesma regra das linhas, então um `nenhum` não passa sem as linhas terem acontecido. a prévia não dá mais conquista: antes `peek` chamava `checkAch`.
6. **recarregar no meio**: `hawkins-run` grava `runNew`, `newAch`, `prov`, o desafio e `onEnd`. testei 4 escolhas, recarreguei e terminei: 17 escolhas inéditas de 17.
7. **fita vista = partida**: a fita grava `auto` e `prova`. fita antiga sem `auto` passa por `inferAuto`, que refaz pelas mesmas regras do modo. testei: "você mudou 18 coisas + 2 por consequência" igual na partida e na fita.
8. **final que não aparecia**: numa partida, a tela final sempre mostra o final que entrou no painel, com título e epílogo. na prova seguindo a série, isso dá "quase igual"/"quase a série" e o veredito "você seguiu a série em tudo." o "o que a série fez" do menu continua sem epílogo.
9. **mapa "todas" x "nunca escolhido"**: os dois usam `cnt`/`found`, sem as linhas automáticas. o texto do mapa diz isso.
10. **voltar a fita**: "apaga N escolhas" conta só as da jogadora.
11. **recarregar na tela final**: com `onEnd`, recarregar volta direto pra tela final, sem animação. se a jogadora sai pro menu, aparece o link "ver o último final" enquanto não começar outra partida.
12. **ux**:
    - os toasts ficam embaixo da tela (não cobrem ano, mapa nem pausa) e duram 3,6 s.
    - os escondidos da prévia são agrupados: "2 caminhos escondidos em 1984".
    - "passe o dedo" saiu junto com a lanterna, porque a grade foi trocada pelas pistas.
    - o gráfico é a segunda seção da tela final, e a legenda dá o nome das fitas comparadas.
    - o elenco tem um esmaecido na borda direita pra mostrar que a faixa rola.
    - ligaduras desligadas em tudo (`font-variant-ligatures:none!important`). o shorthand `font:` religava, e "fitas" aparecia como "ftas" no vt323.

### melhorias
1. **veredito** (`verdict`): olha o peso, o número de mudanças da rota e quem trocou de lado (vivos que a série matou, mortos que a série poupou). o texto tem três níveis: "é outra história: 20 mudanças, 6 vivos…", "a história mudou de rumo: 6 mudanças." e "mudou pouco: a série ainda se reconhece.". "ainda é a mesma história" não existe mais. o peso aparece como "+4 que a série (série 26)". a prévia também mostra a diferença do ramo pra opção da série ("+2 que a série").
2. **caminho escondido**: `openedBy` sempre nomeia o gatilho. com um gatilho: "aberto porque em 1983 você escolheu: …" (ou "aconteceu:", se foi consequência). com dois ou mais, nomeia os dois mais recentes: "aberto por duas coisas da sua rota: x (1984) e y (1983)".
3. **tela final curta**: no topo ficam o final, o epílogo, os epílogos de rota, o peso, o veredito e o desafio. depois vêm os botões ("jogar de novo" ocupa a linha inteira; compartilhar, mapa, fitas, menu) e "salvar a fita". em 390x844, "jogar de novo" ficou entre 336 e 777 px do topo nas partidas testadas. o salvar ficou até 1085 px. mudanças, gráfico, lápides, o que falta, rota e conquistas viraram seções recolhíveis (`<details>`), cada uma com o resumo no título. a animação cobre só o topo e dura uns 2 s (antes eram 900 ms por item).
4. **"cânone" virou "a série"** nas opções, na prévia, no sobre, na legenda, na meta e na mensagem de erro.
5. **pistas por ano**: cada ano vira um botão com quantos escondidos faltam ("1986 · 3"). tocar mostra as pistas. se a jogadora já viu um gatilho, a pista mostra esse gatilho ("abre se em 1984 você escolher: …", até dois). se não viu, a dica é vaga ("2 caminhos abrem com alguma escolha em 1985 ou depois."). pistas iguais são agrupadas. os anos completos aparecem com ✓ e ficam desabilitados.
6. **desafios** (`roll`): o sorteio tem peso. o desafio ainda não cumprido vale 2, mais 1 se a condição pede um ramo nunca escolhido; os pesos ficam 1/2/4/6. o último desafio jogado (`last` no progresso) e o que está na tela ficam de fora. desafios impossíveis no modo também, por exemplo os que pedem ramo ousado no normal. desafio cumprido vai pra `des` no progresso.
7. **jogar daqui**: cada fita tem um botão "jogar daqui", que abre o mapa da fita. o mapa da tela final de uma fita vista faz o mesmo. tocar numa escolha da jogadora pergunta e começa uma partida no modo da fita: o que vinha antes fica, e a linha tocada é escolhida de novo. o sorteio da prova e as consequências da fita são mantidos.
8. **prova sorteada**: `rollProva` sorteia uma linha `prova: true` por `ano`, e a linha de id `fim` entra sempre. o sorteio fica em `prov` na partida e sobrevive a recarregar. uma partida antiga sem `prov` usa todas as linhas marcadas, como antes.
9. **epílogos de rota**: lê `epilogos`, mostra até 3 que valem, na ordem, logo abaixo do epílogo do final, com a mesma `test()`. sem a lista, nada muda.
10. **cartão pra compartilhar**: canvas 1080x1350 com fundo, vinheta, risco da fenda e scanlines. mostra o nome do final, o epílogo, o peso comparado à série, até 3 mudanças da jogadora (as que mais mexeram no peso, em ordem de ano) e os nomes das lápides. espera `document.fonts.ready`. usa `navigator.share` com arquivo quando `canShare` aceita; se não, baixa `arvore-de-hawkins.png`. se a jogadora fechar o menu de compartilhar, o png não baixa. o canvas também liga "fi"/"fl" no vt323, então o texto recebe um zero-width non-joiner nesses pares.

## como testei
- servidor `python3 -m http.server 8791` em `/tmp/rev/site` (só esse foi iniciado e já foi encerrado). playwright com chrome, 390x844 com toque. js-yaml e fontes servidos localmente pelo `route`.
- scripts em `/tmp/wt/`: `lib.py`, `t1.py`, `t2.py`, `t3.py`, `t5.py`. logs em `log1.txt` a `log5.txt` e `o1.txt` a `o3.txt`, screenshots em `/tmp/wt/shots/`.
- **t1 (prova)**:
  - 8 começos seguidos com sorteios diferentes de `prov`.
  - "o will não volta" faz "o will possuído" virar jogada (luzes / volta um ano depois).
  - cartões com consequências; pistas por ano; download do cartão (png aberto e conferido).
  - recarregar na tela final volta pra ela; "ver o último final" no menu.
- **t2 (normal)**:
  - 4 escolhas, conferido `runNew`/`newAch` no storage, mapa sem "???" de ousados e cabeçalho medido, "voltar a fita" ("apaga 1 escolha").
  - recarregar e terminar: inéditas certas; salvar fita e ver (mudanças iguais à partida).
  - "jogar daqui" a partir da 3ª escolha, desfazer, terminar.
- **t3 (doideira)**:
  - prova seguindo a série: mostra "quase igual" com epílogo.
  - sorteio de desafios, desafio aceito, partida inteira e recarregar no fim.
  - cancelar depois de 1 escolha: nenhuma conquista nova. cancelar depois de 3: só "cancelada cedo".
- **t5 (desktop 1280, reduced motion, teclado)**:
  - números e enter jogam a partida; esc abre a pausa com 11 telas inert e o foco no "continuar"; esc fecha e o foco volta pro "escolher".
  - fim sem animação; `<summary>` abre pelo teclado; download do cartão.
- sintaxe: `node /tmp/wt/syntax.js /tmp/w/arvore.html` (new Function no último script): ok.
- zero erros de página e de console em todas as rodadas. `scrollWidth` 390 em todas as telas finais.
- rodei t1, t2 e t3 duas vezes: com a minha cópia `/tmp/wc/arvore.yaml` (mais `epilogos` de teste e `chicago` como segunda candidata de 1984 na prova) e com a versão mais recente de `/tmp/w/arvore.yaml` (md5 a56463cf…, 15 linhas candidatas e 30 epílogos). as duas passaram.

## o que ficou de fora
- **"o hóspede"** (`todos: [hospedeiro]`) continua saindo na escolha de 1984, porque a única linha da condição é 1984. a descrição fala de 1985. pra esperar 1985, o yaml precisa citar o ramo de 1985 na condição, ou usar o campo novo `apos` (abaixo). o mesmo vale pra qualquer conquista cuja descrição fale de algo depois das linhas da condição.
- a lanterna saiu com a grade de "?". se fizer falta, dá pra pôr de volta por cima das pistas.
- a contagem da prova inclui as linhas cuja opção da série pode ser fechada. é uma aproximação: um ramo escondido nessas linhas pode só aparecer como consequência, sem ser escolhido.
- as pistas vagas dizem só "a partir de qual ano". não tentei dizer de qual linha, pra não entregar o gatilho.
- elenco com 17 nomes, telas binárias do normal e cartão por escolha na prova: são problemas de design ou dados e ficaram como estavam.
- `navigator.share` com arquivo não foi testado num celular de verdade: o headless não tem share. o caminho testado foi o do download.

## contratos de dados que o código lê
- `linhas[].prova: true`: candidata da prova. o código sorteia uma por `ano`. a linha com `id: fim` entra sempre, marcada ou não.
- `epilogos: [{id, quando, texto}]` no topo: até 3, na ordem da lista, só quando há um final com epílogo. `quando` usa o mesmo formato de `finais`.
- `conquistas[].quando.apos: <id de linha>` (**novo, opcional**): a conquista só sai depois que essa linha passou. o yaml de hoje não usa.
- condições já existentes, todas suportadas por `test()`:
  - `todos`, `algum`, `nenhum`;
  - `tensao_min`, `tensao_max`, `abaixo_canone`;
  - `mortos_min`, `mortos_max`, `ocultos_min`, `escolhas_min`, `mudancas_max`;
  - `canone`, `completa`, `cancelada`, `cancelada_antes`;
  - `vistos_min`, `vistos_todos`.
  - `ocultos_min` conta só os escondidos escolhidos pela jogadora.
  - `mudancas_max` conta todas as diferenças da rota, consequências incluídas.
- storage novo:
  - `hawkins-run` ganhou `prov`, `runNew`, `newAch`, `chal` e `onEnd`.
  - `hawkins-prog` (e o doc `progresso` no db) ganhou `des`, `runs` e `last`.
  - cada fita ganhou `auto` e `prova`. tudo dentro de try/catch, no mesmo padrão de antes.
