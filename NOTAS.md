# notas do código

- `index.html`: o jogo inteiro (árvore e ilha de edição), um arquivo só. Lê `arvore.yaml` e `ilha.yaml` com js-yaml (cdnjs, com jsdelivr de reserva).
- `arvore.yaml`: linhas, ramos, finais, conquistas, desafios e epílogos da árvore. O cabeçalho explica o formato. Ramos com `precisa: {marcas: [...]}` só existem se a ilha ligou a marca.
- `ilha.yaml`: a ilha de edição (temporada 3). Formato em `docs/CONTRATO.md`.
- No claude.ai o progresso vai pro db do artefato; fora dele, pro localStorage. O crítico ao vivo usa a capacidade `sample` e some fora do claude.ai.
- Checagens: `python3 docs/verifica-arvore.py arvore.yaml` (alcance e travas) e `python3 docs/verifica-ilha.py` (ids, combos, notas das rotas; espera os yaml em /tmp/ilha, ajustar o caminho).
- Testar servindo a pasta (`python3 -m http.server`) e jogando em 390x844.
- O artefato e este repositório têm os mesmos arquivos em 21 dez 2026; quando um muda, o outro também.
- `docs/`: relatório do Fable jogando, notas dos agentes de código e de dados, fontes da temporada 3.
