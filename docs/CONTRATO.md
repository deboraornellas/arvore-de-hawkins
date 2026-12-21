# contrato de dados: ilha de edição (temporada 3)

arquivo novo: ilha.yaml (carregado pelo mesmo index.html, junto com arvore.yaml).

```yaml
ilha:
  titulo: ilha de edição
  orcamento_inicial: 20        # versão de teste: só a 3, começa com sobra
  custos: {fala: 1, cena: 2, mover: 2, juntar: 3, arco: 4, matar: 5, reviver: 6, plantar: 5, trama: 7, antagonista: 9}
temporadas:
  - id: t3
    ano: 1985
    titulo: "..."
    contexto: "uma frase situando a temporada"
    cenas:
      - id: c01
        ep: 1                  # episódio 1..8
        titulo: "..."
        texto: "a cena como ela é na série, 1 a 3 frases"
        versoes:               # como a cena fica se certas marcas estão ligadas (a primeira que vale ganha)
          - quando: {todos: [inimigo_militar]}
            texto: "..."
            origem: "porque você trocou a rússia pelo exército"   # mostrado na tela
        edicoes:
          - id: e_x
            rotulo: "o que o jogador escolhe, curto"
            tipo: cena         # chave de ilha.custos
            custo: 2           # opcional; se faltar, usa ilha.custos[tipo]
            previa: "o que muda, 1 a 2 frases"
            liga: [marca_a]    # marcas ligadas ao aplicar
            precisa: {todos: [...]}       # opcional, condição pra aparecer/estar disponível
            fechado_por: [ids de edições]  # opcional, edições incompatíveis
combos:
  - id: programa
    nome: "o programa volta em 1985"
    edicoes: [e_a, e_b, e_c]   # aplicadas juntas = desconto
    desconto: 6                # abatido quando a última do combo é aplicada
    epilogo: "..."
epilogos:                      # consequências na 4 e na 5, mostradas no fim (até 4 que valem, na ordem)
  - {id, quando: <condição>, texto}
pendencias:                    # o que foi plantado e não colhido, arco sem fim etc. alimenta tela final e crítico
  - {id, criterio: continuidade|arco|consequencia|plantio|ousadia, quando: <condição>, texto, peso: -1..-3}
creditos:                      # o que foi bem feito, mesma forma, peso +1..+3
  - {id, criterio, quando, texto, peso}
criticos:                      # vozes escritas, funcionam sem claude
  - id: jornal
    nome: "a crítica do jornal"
    frases: [{quando: <condição>, texto}]   # mostra até 2 que valem por crítico
arvore:                        # crossover: marca da ilha abre ramo oculto na árvore
  - {marca: kali_na_3, ramo: <id de ramo em arvore.yaml>}
```

condições: mesmo formato da árvore (todos, algum, nenhum, ...), mas os ids são MARCAS ou ids de edição.
condições na árvore: arvore.yaml ganha a chave nova `marcas: [x]` dentro de precisa/condições dos ramos ocultos
abertos pela ilha. o código da árvore resolve `marcas` lendo as marcas salvas da ilha.

nota (0 a 10): calculada pelo código: base 5 + soma de pesos de creditos e pendencias que valem, limitada a 0..10,
mostrada com uma linha por critério. o claude (capability sample) só escreve o texto da crítica ao vivo.
