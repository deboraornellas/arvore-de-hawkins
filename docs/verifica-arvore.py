# verificador de alcance e de travas. uso: python3 verifica.py arvore.yaml
import sys, random, collections, re
sys.path.insert(0, '/tmp/dados'); from arv import Arv
path = sys.argv[1] if len(sys.argv) > 1 else '/tmp/w/arvore.yaml'
T = Arv(path); L, A, d = T.L, T.A, T.d; erros = []; avisos = []
def E(*a): erros.append(' '.join(map(str, a)))
# 1. estrutura
ids = [r['id'] for r in T.R]
for x, n in collections.Counter(ids).items():
    if n > 1: E('id repetido', x)
for i, l in enumerate(L):
    if sum(1 for r in l['ramos'] if r.get('canone')) != 1: E('linha sem um canone só', l['id'])
    for r in l['ramos']:
        if r['fonte'] not in ('canone', 'fas', 'critica', 'claude', 'voce'): E('fonte', r['id'])
        if r['tensao'] not in (0, 1, 2, 3): E('tensao fora de 0..3', r['id'])
        if not r.get('canone') and not r.get('eco'): E('sem eco', r['id'])
        if bool(r.get('morto')) != bool(r.get('epitafio')): E('morto/epitafio', r['id'])
        for k in ('precisa', 'fechado_por'):
            for x in r.get(k, []):
                if x not in A: E(r['id'], k, 'id inexistente', x)
                elif T.li[x] >= i: E(r['id'], k, 'aponta pra linha igual ou posterior', x)
        if r.get('oculto') and not (1 <= len(r.get('precisa', [])) <= 2): E('oculto sem gatilho de 1 ou 2 ids', r['id'])
        if not r.get('ousado') and r.get('precisa') and all(A[x].get('ousado') for x in r['precisa'] if x in A):
            E('ramo normal que só abre por ramo ousado', r['id'])
def refs(q):
    return [x for k in ('todos', 'algum', 'nenhum') for x in (q or {}).get(k, [])]
grupos = {'finais': d['finais'], 'conquistas': d['conquistas'], 'desafios': d['desafios'], 'epilogos': d.get('epilogos', [])}
for g, itens in grupos.items():
    for x, n in collections.Counter(it['id'] for it in itens).items():
        if n > 1: E(g, 'id repetido', x)
    for it in itens:
        for x in refs(it['quando']):
            if x not in A: E(g, it['id'], 'id inexistente', x)
        ca = (it['quando'] or {}).get('cancelada_antes')
        if ca and ca not in [l['id'] for l in L]: E(g, it['id'], 'linha inexistente', ca)
for e in grupos['epilogos']:
    if set(e) != {'id', 'quando', 'texto'}: E('epilogo com campos errados', e.get('id'))
# 2. travas: exploração exata, por estado (ids que algum portão posterior olha)
olha = [set() for _ in L]
for i, l in enumerate(L):
    for r in l['ramos']:
        for x in r.get('precisa', []) + r.get('fechado_por', []):
            for j in range(T.li[x], i): olha[j].add(x)   # x importa do fim da linha li[x] até a linha i
def explora(ous, prov=None):
    """devolve (ids alcançáveis, linhas sorteadas que ficaram com 1 saída, total de estados)"""
    estados = {frozenset()}; alc = set(); uma = collections.Counter(); n = 0
    for i, l in enumerate(L):
        novos = set(); c = A[T.can[i]]
        for p in estados:
            av = [r for r in l['ramos'] if T.okm(r, p, ous)]
            if not av: E('TRAVA: linha', l['id'], 'sem saída. modo', 'com ousados' if ous else 'normal', 'sorteio', prov, 'estado', sorted(p)); continue
            if prov is not None and i not in prov:
                esc = [c] if c in av else av           # segue a série; se ela fechou, qualquer saída aberta
            else:
                esc = av
                if prov is not None and len(av) == 1: uma[l['id']] += 1
            for r in esc:
                alc.add(r['id']); novos.add(frozenset((p | {r['id']}) & olha[i]))
        estados = novos; n += len(estados)
    return alc, uma, n
alc = {}
alc['normal'], _, n1 = explora(False); alc['doideira'], _, n2 = explora(True)
alc['prova'] = set(); sort = list(T.sorteios()); uma_tot = collections.Counter()
for ous in (True, False):          # prova com e sem ramos ousados, pra valer nas duas decisões do código
    for pv in sort:
        a, uma, _ = explora(ous, pv)
        if ous: alc['prova'] |= a; uma_tot.update(uma)
print('linhas', len(L), '| ramos', len(T.R), '| ocultos', sum(1 for r in T.R if r.get('oculto')), '| ousados', sum(1 for r in T.R if r.get('ousado')),
      '| finais', len(d['finais']), '| conquistas', len(d['conquistas']), '| desafios', len(d['desafios']), '| epilogos', len(grupos['epilogos']))
print('peso da série', T.ct, '| sorteios de prova', len(sort), '| candidatas por ano', {k: [L[i]['id'] for i in v] for k, v in T.anos.items()})
print('estados explorados: normal', n1, 'doideira', n2)
for r in T.R:
    if r['id'] not in alc['normal'] | alc['doideira']: E('ramo inalcançável em qualquer modo', r['id'])
    if not r.get('ousado') and r['id'] not in alc['normal']: E('ramo não ousado inalcançável no normal', r['id'])
print('ramos alcançáveis: normal', len(alc['normal']), '| doideira', len(alc['doideira']), '| prova', len(alc['prova']))
if uma_tot: avisos.append('prova: linha sorteada que pode ficar com uma saída só (vira consequência): %s' % dict(uma_tot))
# 3. alcance de finais, conquistas, desafios e epilogos: busca guiada
rnd = random.Random(7)
def busca(q, mode, tent=4000, quer_final=None):
    q = q or {}
    for t in range(tent):
        want = set(q.get('todos', []))
        if q.get('algum'): want.add(rnd.choice(q['algum']))
        if quer_final:   # condição do final + sorteio
            pass
        for _ in range(4):
            for x in list(want):
                pr = A[x].get('precisa')
                if pr and not want & set(pr): want.add(rnd.choice(pr))
        avoid = set(q.get('nenhum', []))
        for x in want: avoid |= set(A[x].get('fechado_por', []))
        if t % 3 == 2: want = set(q.get('todos', []))     # variação: sem fechar os precisa
        peso = (1 if 'tensao_max' in q or 'mortos_max' in q else -1 if 'tensao_min' in q or 'mortos_min' in q else 0) if t % 2 else 0
        try: p, _ = T.run(mode, rnd, want=want, avoid=avoid - want, peso=peso)
        except RuntimeError as e: E(str(e)); return False
        c = T.ctx(p)
        if quer_final:
            if T.final(c)['id'] == quer_final: return True
        elif T.test(q, c): return True
    return False
def modos(q, quer_final=None):
    return [m for m in ('normal', 'doideira', 'prova') if busca(q, m, quer_final=quer_final)]
meta = ('cancelada', 'vistos_min', 'vistos_todos', 'cancelada_antes')
tab = {}
for g, itens in grupos.items():
    for it in itens:
        q = it['quando'] or {}
        if any(k in q for k in meta): tab[(g, it['id'])] = ['(meta)']; continue
        if q.get('canone'): tab[(g, it['id'])] = ['normal', 'doideira', 'prova'] if T.test(q, T.ctx(list(T.can))) and T.final(T.ctx(list(T.can)))['id'] == 'fita' else []; continue
        ms = modos(q, quer_final=it['id'] if g == 'finais' else None)
        tab[(g, it['id'])] = ms
        if not ms: E(g, it['id'], 'inalcançável em qualquer modo')
        if g == 'desafios' and 'normal' not in ms: E('desafio fora do modo normal', it['id'])
for g in grupos:
    so_d = [i for (gg, i), ms in tab.items() if gg == g and 'normal' not in ms and ms != ['(meta)']]
    print('%-10s %d itens | fora do normal: %s' % (g, len(grupos[g]), so_d))
print('finais fora da prova:', [i for (g, i), ms in tab.items() if g == 'finais' and 'prova' not in ms])
# 4. texto
proib = [r'\bchute', r'tens[ãa]o poss[ií]vel', r'\bclaude\b', r'\bia\b', r'\bvocês\b', '—', r'\?\?\?', r'\bc[âa]none\b', r'temporada', r'epis[óo]dio', r'n[úu]cleos', r'reta final', r'na série', r'da série', r'\btv\b', r'não é [^.]*, é ', '!']
def textos():
    for l in L:
        yield 'linha ' + l['id'], l['titulo'] + ' ' + l.get('contexto', '')
        for r in l['ramos']:
            yield r['id'], ' '.join(str(r.get(k, '')) for k in ('texto', 'descricao', 'eco', 'epitafio'))
    for f in d['finais']: yield 'final ' + f['id'], f['titulo'] + ' ' + f['epilogo']
    for e in grupos['epilogos']: yield 'epilogo ' + e['id'], e['texto']
    for c in d['conquistas']: yield 'conquista ' + c['id'], c['nome'] + ' ' + c['desc']
    for c in d['desafios']: yield 'desafio ' + c['id'], c['texto']
for onde, t in textos():
    fala_jogadora = onde.startswith(('conquista', 'desafio'))
    for pr in proib:
        if fala_jogadora and pr in (r'na série', r'da série'): continue
        if re.search(pr, t): E('texto proibido', pr, 'em', onde)
    if t != t.lower(): E('maiúscula em', onde)
for l in L:
    for r in l['ramos']:
        if not re.match(r'^(o|a|os|as|um|uma|todo|quem|só|ninguém|hawkins) ', r['texto']): avisos.append('rótulo sem artigo: %s "%s"' % (r['id'], r['texto']))
print('\nAVISOS (%d)' % len(avisos)); [print('  ', a) for a in avisos]
print('ERROS (%d)' % len(erros)); [print('  ', e) for e in erros[:60]]
sys.exit(1 if erros else 0)
