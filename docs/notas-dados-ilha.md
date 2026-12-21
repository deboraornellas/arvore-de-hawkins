# notas dos dados da ilha de edição

## o que tem

- **ilha.yaml**: 36 cenas (ep 1 a 8), 30 edições, 31 marcas, 165 versões de cena, 4 combos, 25 epílogos, 27 pendências, 24 créditos, 4 críticos (12 a 15 frases cada), 11 pares de crossover.
- **arvore.yaml**: 11 ramos ocultos novos (10 abertos por marca e `hopcasa`, que depende de `joychave`), chave `marcas` documentada no cabeçalho, ajustes em condições que já existiam.
- **fontes-t3.md**: cena por cena com link, tabela das reclamações da crítica, o que foi usado da 5 e da 4.
- **verifica-ilha.py**: roda com `python3 verifica-ilha.py`. passa sem erro.

## segunda rodada (respostas da autora)

1. **resgate em 1985, dividido em duas edições (terceira rodada):** as duas ficam na cena c28.
   - `e_resgate_kali`: arco, custo 4, precisa de `kali_na_3`, liga `resgate_kali`. com o exército, o steve e a robin abrem a cela 008. sem o exército, a kali foi levada pro hospital de hawkins e sai de lá. ela vai embora com os byers.
   - `e_resgate_gravidas`: arco, custo 4, precisa de `gravidas_na_3`, liga `resgate_gravidas`. a nancy e o jonathan tiram as doze mulheres pela lavanderia do hospital.
   - combo `resgate` ("ninguém fica na base"): as duas juntas, desconto 2, saem por **6**. o pedido era uns 7, mas com 7 o programa (14) mais os dois resgates dava 21 e não cabia no orçamento de 20.
   - versões separadas por marca: seis em c28, mais c31, c33, c35 e c36 pra kali e c32 pras grávidas.
   - epílogos: `ep_resgate_kali` e `ep_resgate_gravidas`. `ep_kali` some com o resgate da kali e `ep_gravidas_escolha` com o das grávidas. `ep_kline` e `ep_luto` saíram na rodada anterior pra manter 25.
   - créditos: `cr_resgate_kali` (arco +2) e `cr_resgate_gravidas` (plantio +1).
   - pendências: `p_resgate_quinta` (-1, só a kali: 1987 perde a prisioneira), `p_resgate_so_kali` e `p_resgate_so_gravidas` (-1 cada: salvou uma e deixou a outra), `p_resgate_facil` (-1 sem o exército). cada resgate apaga a pendência da sua ponta solta; o das grávidas também apaga "programa sem prova".
   - críticos: frases separadas por marca, e uma do roteirista pra quem salva só a kali.
   - árvore: ramo novo `kalicasa` ("a kali já mora em hawkins", linha kali, peso 0), aberto por `resgate_kali`. `baseaberta` abre por qualquer um dos dois resgates. `kalibusca` continua valendo com ou sem resgate (em 1987 a dra. kay prende a kali na base e a el tira ela de lá); com `resgate_kali`, a jogadora escolhe entre os dois ramos na mesma linha.
2. **orçamento:** continua 20.
3. **lucas:** quem morre é a mãe, a sue sinclair. id da edição e marca não mudaram (`e_morre_sinclair`, `morre_sinclair`), custo 5.
4. **mortes grandes na árvore:**
   - `morre_karen` abre `bilkaren` (linha billy, 1985, peso 2, lápide da karen). o billy sobrevive nesse ramo, porque o campo `morto` guarda um nome só. `bilkaren` entra no precisa de `bilalvo` e `bilfim` e fecha o ramo `karen` de 1987.
   - `morre_joyce` abre `joychave` (linha starcourt, 1985, peso 3, lápide da joyce). o hopper sai vivo. `joychave` fecha os nove ramos de 1986 da linha grupo que supõem a joyce viva, mais `aleprisao`, `hopcela` e `joycem`. sobra `hopcasa` (oculto comum, precisa `joychave`): o hopper se muda pra casa dos byers.

## as seis edições da autora

| edição | tipo | custo | marca |
|---|---|---|---|
| e_exercito | antagonista | 9 | inimigo_militar |
| e_gravidas | trama | 7 | gravidas_na_3 |
| e_kali | arco | 4 | kali_na_3 |
| e_pazes / e_pazes_cedo | cena / plantar | 2 / 5 | pazes_fofas / pazes_plantadas + pazes_fofas |
| e_billy_max | arco | 4 | billy_ambiguo |
| e_billy_vive | reviver | 6 | billy_vivo |
| e_morre_ted, claudia, susan, sinclair (a mãe do lucas), karen, joyce | matar | 3, 4, 4, 5, 6, 9 | morre_x + luto_familia |
| e_resgate_kali | arco | 4 | resgate_kali |
| e_resgate_gravidas | arco | 4 | resgate_gravidas |

combos: resgate (4+4, desconto 2, sai por 6), programa (9+7+4, desconto 6, sai por 14), irmaos (billy_max + billy_vive, desconto 3, sai por 7), sombrio (morre_karen + billy_max, desconto 2, sai por 8).

as 15 pequenas: e_hopper_conversa (2), e_hopper_enzo (2), e_hopper_alexei (1), e_will_ouvido (2), e_will_el (1), e_colina (3), e_grupo_cedo (2), e_base (4), e_nancy_publica (4), e_jon_apoia (1), e_max_el (2), e_lucas_max (2), e_luto (2), e_poder (3), e_kline (2).

## decisões que tomei e a autora pode querer mudar

1. **sem as edições de resgate, a kali e as grávidas não são salvas em 1985.** com o exército, a kali está numa cela debaixo do shopping e a dra. kay tira ela de helicóptero antes da explosão; as grávidas ficam numa ala do hospital e somem em julho. o resgate fica pra 1987 (epílogos e ramos da árvore). motivo: o ramo da árvore abre por uma marca só, então precisa valer com ou sem o exército.
2. **versão menor sem o exército:** a el vê a kali numa cela longe de hawkins e não pode fazer nada; a ala das grávidas é de um "programa federal" que ninguém explica. as duas levam pendência se ficarem soltas.
3. **com o exército, o alexei vira um físico soviético desertor que trabalha pra dra. kay.** assim o murray, o russo e o slurpee continuam. o grigori vira "o tenente akers", nome emprestado do militar que mata a kali em 1987, e o hopper mata ele na máquina.
4. **com o exército, o hopper some do mesmo jeito e acorda numa cela em nevada.** a cena final troca "o americano não" por "o xerife não". a ligação pro número do owens é atendida pela dra. kay.
5. **a joyce morta deixa o hopper vivo.** ele volta pra sala de controle e gira as chaves. ninguém se muda pra califórnia. é a edição que mais reescreve o fim (c31 a c36).
6. **onde cada pai ou mãe morre:** karen levada pelo billy na piscina (ep 2); susan levada pelo billy num jantar em casa (ep 3); claudia no corredor do hospital (ep 5); ted com os possuídos (ep 6); sue sinclair no starcourt procurando a erica (ep 8); joyce na sala das chaves (ep 8).
7. **e_pazes e e_pazes_cedo se fecham** (fechado_por recíproco). a versão plantada liga as duas marcas.
8. **"o poder da el começa a cobrar" é tipo plantar com custo 3**, abaixo da tabela (5), pra caber na faixa de 1 a 4.
9. **uma cena mostra uma versão só.** com muitas marcas ligadas, a mais específica ganha e as outras somem daquela cena. escrevi combinações pros casos fortes (programa inteiro, karen + billy, billy vivo + karen, joyce + exército). as marcas pequenas aparecem em pelo menos duas cenas pra não sumir. kline_cai é a mais frágil (ver avisos).
10. **ep_gravidas_filhos é invenção:** sem a kali, o sangue é de amostras guardadas do brenner e as crianças nascem em 1986. na série as grávidas da 5 morrem.

## a nota

base 5 + pesos, de 0 a 10. o canon já leva 4 pendências (will, hopper, luto, russos) e 3 créditos (praia, carta, hopper some). `cr_programa` está em +1 (mudança da coordenação).

| rota | gasto | nota | por critério |
|---|---|---|---|
| canon intocado | 0 | 4 | arco -2, continuidade -1, plantio +2 |
| só o combo do programa | 14 | 6 | arco -2, consequência -2, continuidade +1, ousadia +1, plantio +3 |
| combo + pazes + billy e max | 20 | 8 | arco 0, consequência -2, continuidade +1, ousadia +1, plantio +3 |
| combo + nancy + luto | 20 | 9 | arco -2, consequência 0, continuidade +1, ousadia +1, plantio +4 |
| **programa + resgate da kali** | 18 | 6 | arco 0, consequência -3, continuidade 0, ousadia +1, plantio +3 |
| **programa + resgate das grávidas** | 18 | 7 | arco -2, consequência -2, continuidade +1, ousadia +1, plantio +4 |
| **programa + os dois resgates** | 20 | 9 | arco 0, consequência -1, continuidade 0, ousadia +1, plantio +4 |
| **kali + resgate, sem exército, com consertos** | 18 | 7 | arco +2, consequência +1, continuidade -2, plantio +1 |
| **grávidas + resgate + nancy + luto + will** | 20 | 7 | arco -2, consequência +1, continuidade -1, plantio +4 |
| **kali + grávidas + os dois resgates, sem exército** | 19 | 6 | arco 0, consequência 0, continuidade -2, plantio +3 |
| tudo barato (11 edições pequenas) | 20 | 6 | arco +2, consequência +1, continuidade -1, ousadia -3, plantio +2 |
| barato escolhido a dedo | 18 | 7 | arco +3, consequência +1, continuidade -1, ousadia -3, plantio +2 |
| tudo sombrio (karen + billy e max, luto, kali solta) | 18 | 7 | arco -3, consequência +2, continuidade -1, ousadia +1, plantio +3 |
| sombrio caprichado (irmãos + karen + luto + pazes plantadas) | 20 | 10 | arco +3, consequência +1, continuidade -1, ousadia +1, plantio +2 |
| sombrio pesado (joyce + billy e max + luto + kali solta) | 20 | 3 | arco -3, consequência +1, continuidade -3, ousadia +2, plantio +1 |
| sombrio descuidado (joyce + billy vivo sem arco + kali solta) | 20 | 0 | arco -6, consequência -2, continuidade -3, ousadia +2 |
| mortes baratas e pontas soltas | 20 | 0 | arco -6, consequência -1, continuidade -1, plantio -1 |
| irmãos + pazes plantadas + consertos | 20 | 9 | arco +3, consequência +1, continuidade -1, plantio +1 |

a nota separa as rotas: canon 4, barato 6 a 7, combo sozinho 6, combo bem acompanhado 8 a 9, sombrio de 0 a 10 conforme o cuidado. os dois resgates levam o programa de 6 a 9 gastando os 6 pontos que sobram. um só rende menos: com a kali fica em 6, com as grávidas em 7, porque salvar uma e deixar a outra leva pendência.

o que segura cada faixa:
- só edição pequena leva "não arrisca nada" (ousadia -3). o teto do barato fica em 7.
- o combo sozinho perde 1 por tirar kamchatka da temporada seguinte e 1 por não deixar prova do programa em hawkins. a matéria da nancy ou o resgate apagam a segunda.
- o resgate sem o exército rende menos: paga a ponta solta, mas leva "fácil demais".
- billy vivo sem as três cenas com a max custa caro: -2, mais a perda do crédito da praia.
- a joyce dá ousadia +2 e continuidade -2, e apaga os créditos da carta e do sumiço do hopper. com luto, hopper consertado e pazes chega a 7.

uma rota ainda tem bruto 11 (sombrio caprichado). as outras de 20 pontos ficam em 8 ou 9.

## crossover

| marca | ramo novo | linha | peso | o que abre |
|---|---|---|---|---|
| inimigo_militar | hopcela | russia (1986) | 0 | o hopper preso em nevada, solto em semanas |
| kali_na_3 | kalibusca | kali (1987) | 0 | a el tira a kali da base e ela chega viva ao fim |
| gravidas_na_3 | gravidasfora | hawkins (1987) | 1 | as grávidas saem vivas da base |
| resgate_kali ou resgate_gravidas | baseaberta | hawkins (1987) | 1 | a turma esvazia a base de novo |
| resgate_kali | kalicasa | kali (1987) | 0 | a kali já mora em hawkins e chega viva ao fim |
| billy_vivo | bilcasa | billy (1985) | 1 | o billy sobrevive e fica do lado do grupo |
| morre_karen | bilkaren | billy (1985) | 2 | o billy leva a karen; lápide da karen |
| morre_joyce | joychave | starcourt (1985) | 3 | a joyce morre na sala das chaves; lápide da joyce |
| will_ouvido | wmikeouve | willsai (1986) | 0 | o mike pergunta e o will conta |
| max_el | maxconta | vecna (1986) | 1 | a max conta pra el e o vecna solta ela |

formato: `precisa: {marcas: [x]}` no lugar da lista de ids. nenhum ramo novo baixa o peso mínimo da linha, então a faixa de tensão do cabeçalho (5 a 43) continua valendo no mínimo. não recalculei o máximo: `joychave` (peso 3) entra numa linha cujo teto já era 3.

outros ajustes em arvore.yaml:
- contexto da linha russia: "numa prisão na rússia" virou "preso longe de hawkins", pra valer com hopcela.
- bilcasa e bilkaren entraram no precisa de bilalvo e bilfim, e no epílogo billyquarto.
- kalibusca e kalicasa entraram no precisa de elfinge e irmas, e no nenhum dos epílogos irmaenterro e semirma.
- hopcela e joychave entraram no epílogo ultimoano; maxconta na conquista que pede a max acordada; joychave no nenhum do epílogo joycedois e de um final que cita a joyce.

## dúvidas e avisos

1. não rodei o verificador original da árvore (não está na pasta). o meu confere ids, ordem das linhas e peso mínimo, não as rotas. vale rodar o original por causa de `joychave`, que fecha muitos ramos de 1986.
2. `hopcela` usa `fechado_por` pra só abrir quando o hopper sumiu. se a linha starcourt ganhar ramo novo, ele precisa entrar nessa lista.
3. em `bilkaren` o billy sobrevive. na ilha, com `morre_karen` sozinha, ele morre. a diferença vem do campo `morto`, que guarda um nome só.
4. o nome "tenente akers" em 1985 e o "rádio às 19h40" das pazes são liberdades minhas.
5. a nota do canon é 4. se a série intocada devia tirar 5, basta tirar uma das quatro pendências do canon.
6. uma cena mostra uma versão só. `kline_cai` perdeu o epílogo nesta rodada: com o exército ligado, ela não muda cena nenhuma (as versões do exército ganham em c25 e c32).
7. os itens marcados [de memória] em fontes-t3.md precisam de conferência, principalmente os da temporada 4.

## quarta rodada: cenas curtas

a autora achou o texto das cenas verboso. reescrevi só o `texto` das 36 cenas e das 165 versões: uma frase, ou duas curtas. a versão diz só o que mudou; o porquê fica na `origem`. média por texto: de 53,8 palavras pra 13,7 (cenas: 45,7 pra 14,0; versões: 55,6 pra 13,7). o maior texto tem 17 palavras; 70 dos 201 passam de 14, quase todos com duas frases. sete títulos com mais de 4 palavras foram encurtados (c03, c07, c10, c14, c18, c25, c27). edições, prévias, epílogos, críticos, ids, marcas e condições não mudaram (conferido por comparação do yaml).

detalhes de cenário que saíram das cenas continuam citados em críticos e pendências (o uniforme de marinheiro, o slurpee, o pica-pau de pelúcia). os que sustentam frase de crítico ficaram: 19h40, a menina ruiva, a borboleta, o camaro e a bengala, o soro vermelho, a lavanderia, a cela 008, "o xerife não".
