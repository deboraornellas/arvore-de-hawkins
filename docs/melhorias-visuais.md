# Melhorias visuais (branch menos-poluicao)

Feito em 21 dez 2026 no chat "menos poluição visual", a partir de uma cartela de critérios e de notas às cegas da dona do jogo. Medidas, mapas e scripts: repositório `doidices`, `artefatos/arvore-medicao/`. A `main` e a página pública não mudaram.

## O que mudou

- Tipografia: `--ff` (Atkinson Hyperlegible) no lugar de Press Start 2P e VT323; escala de títulos. O nome `--f` já era uma cor, por isso o `--ff`.
- Textos da interface e do `arvore.yaml` mais curtos (descrições, eco, epílogos, finais). Ids, pesos e regras não mudaram.
- Menu: abertura com o título letra a letra que sobe sozinho; luzinhas de natal; botão "jogar" piscando; árvore de escolhas com raízes invertidas sobre a fenda.
- Jogo: cabeçalho em painel, ano grande, ajuda do peso e do elenco em tooltips fechados; raízes de fundo que crescem com `data-lv` (peso); cartões das alternativas com raízes; fim com fenda e reflexo.

## Armadilhas (cada uma já quebrou uma vez)

- `filter: drop-shadow` em elemento filho de SVG não pinta no Safari. Glow em SVG: gradiente radial e traços em camadas. `text-shadow` em texto HTML funciona.
- Não esperar `document.fonts.ready` pra seguir uma animação: com o host de fontes bloqueado (artefato, offline) a promessa pode nunca resolver e a abertura trava. Usar tempo.
- ids e classes colidem com o que já existe (`#tree` já era a ilha de edição). Conferir com grep antes de criar.
- Movimento: nada infinito. A WCAG 2.2.2 pede pausa pra o que se move por mais de 5 s. As luzes e o botão piscam um número fixo de vezes e ficam acesos. Com `prefers-reduced-motion` tudo aparece parado.
- Colorir por função: a cor neutra nos cartões apagou a diferença entre série e alternativa e foi revertida.
- Testar no webkit antes de dizer que um efeito funciona; os testes do chat foram só em Chrome.

## Não feito

Vecna e papa (o Claude não desenha personagens da série; a dona pode desenhar). Tela dos modos: três direções no mood board, nenhuma aplicada. Desktop e fluxos completos não testados.
