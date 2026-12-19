# árvore de hawkins

jogar: https://deboraornellas.github.io/arvore-de-hawkins/

é um site estático: index.html, arvore.yaml, ilha.yaml e thumb.png.
precisa ser servido por http (abrir o index.html direto do disco não carrega os yaml).

rodar no computador:
  python3 -m http.server 8000
  depois abrir http://localhost:8000 no firefox

publicar: subir a pasta inteira em qualquer hospedagem estática
(github pages, netlify, cloudflare pages).

fora do claude.ai:
- o progresso fica guardado só no navegador, não na conta.
- o crítico ao vivo some; os críticos escritos continuam.
- o cartão do final baixa a imagem direto.
- js-yaml e as fontes vêm de cdn, então precisa de internet.
