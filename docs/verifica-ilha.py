#!/usr/bin/env python3
"""verificador da ilha de edição. uso: python3 verifica-ilha.py [pasta]
confere ilha.yaml e os ramos de marca em arvore.yaml, e imprime a nota das rotas típicas."""
import re, sys, os, itertools, yaml

PASTA = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
erros, avisos = [], []
def erro(m): erros.append(m)
def aviso(m): avisos.append(m)

ilha = yaml.safe_load(open(os.path.join(PASTA, 'ilha.yaml'), encoding='utf-8'))
arv = yaml.safe_load(open(os.path.join(PASTA, 'arvore.yaml'), encoding='utf-8'))
base_p = os.path.join(PASTA, 'base-arvore.yaml')
base = yaml.safe_load(open(base_p, encoding='utf-8')) if os.path.exists(base_p) else None

cfg = ilha['ilha']; custos = cfg['custos']; orc = cfg['orcamento_inicial']
cenas = [c for t in ilha['temporadas'] for c in t['cenas']]
pos = {c['id']: i for i, c in enumerate(cenas)}
edicoes = {}; cena_de = {}
for c in cenas:
    for e in c.get('edicoes', []) or []:
        if e['id'] in edicoes: erro(f"edição repetida: {e['id']}")
        edicoes[e['id']] = e; cena_de[e['id']] = c['id']
marcas = {}
for eid, e in edicoes.items():
    for m in e.get('liga', []) or []:
        marcas.setdefault(m, []).append(eid)
validos = set(marcas) | set(edicoes)
CHAVES = {'todos', 'algum', 'nenhum'}

def custo(e): return e.get('custo', custos.get(e['tipo']))
def ids_de(q): return [x for k in CHAVES for x in (q or {}).get(k, [])]
def confere_cond(q, onde):
    if not isinstance(q, dict): erro(f"{onde}: condição não é mapa"); return
    for k in q:
        if k not in CHAVES: erro(f"{onde}: chave de condição desconhecida '{k}'")
    if not ids_de(q): erro(f"{onde}: condição vazia")
    for x in ids_de(q):
        if x not in validos: erro(f"{onde}: id/marca inexistente '{x}'")
def vale(q, ligadas):
    return (all(x in ligadas for x in q.get('todos', [])) and
            (not q.get('algum') or any(x in ligadas for x in q['algum'])) and
            not any(x in ligadas for x in q.get('nenhum', [])))

# ---------- estrutura ----------
def unicos(lista, nome):
    v = [x['id'] for x in lista]
    for i in set(v):
        if v.count(i) > 1: erro(f"{nome}: id repetido {i}")
unicos(cenas, 'cenas')
for k in ('combos', 'epilogos', 'pendencias', 'creditos', 'criticos'): unicos(ilha[k], k)

ep_ant = 0
for c in cenas:
    if not (1 <= c['ep'] <= 8): erro(f"{c['id']}: ep fora de 1..8")
    if c['ep'] < ep_ant: erro(f"{c['id']}: cena fora de ordem")
    ep_ant = c['ep']
    for i, v in enumerate(c.get('versoes', []) or []):
        confere_cond(v.get('quando'), f"{c['id']} versão {i}")
        if not v.get('origem', '').startswith('porque'): erro(f"{c['id']} versão {i}: origem sem 'porque'")
        if not v.get('texto'): erro(f"{c['id']} versão {i}: sem texto")
    # versão mais específica não pode ficar escondida atrás de uma mais geral
    vs = c.get('versoes', []) or []
    for i, a in enumerate(vs):
        for b in vs[i+1:]:
            qa, qb = a['quando'], b['quando']
            if set(qa.get('todos', [])) <= set(qb.get('todos', [])) and not qa.get('nenhum') and not qa.get('algum') \
               and set(qa.get('todos', [])) != set(qb.get('todos', [])):
                erro(f"{c['id']}: versão {qb} nunca aparece, escondida por {qa}")
    if c['ep'] not in range(1, 9): erro(f"{c['id']}: ep")
eps = {c['ep'] for c in cenas}
if eps != set(range(1, 9)): erro(f"episódios sem cena: {set(range(1,9)) - eps}")

for eid, e in edicoes.items():
    if e['tipo'] not in custos: erro(f"{eid}: tipo desconhecido {e['tipo']}")
    if custo(e) is None or custo(e) > orc: erro(f"{eid}: custo inválido ou acima do orçamento")
    if not e.get('liga'): erro(f"{eid}: não liga marca nenhuma")
    for k in ('rotulo', 'previa'):
        if not e.get(k): erro(f"{eid}: sem {k}")
    for f in e.get('fechado_por', []) or []:
        if f not in edicoes: erro(f"{eid}: fechado_por inexistente {f}")
        elif eid not in (edicoes[f].get('fechado_por') or []): erro(f"{eid}: fechado_por {f} não é recíproco")
    if e.get('precisa'):
        confere_cond(e['precisa'], f"{eid} precisa")
        # alcançável: existe conjunto de edições anteriores/compatíveis que satisfaz
        nec = set(e['precisa'].get('todos', []))
        if eid in nec: erro(f"{eid}: precisa de si mesma")

# toda marca muda uma cena seguinte ou um epílogo
def positivo(q, m): return m in q.get('todos', []) or m in q.get('algum', [])
so_epilogo = []
for m, eds in marcas.items():
    p0 = min(pos[cena_de[e]] for e in eds)
    depois = [c['id'] for c in cenas if pos[c['id']] > p0 and any(positivo(v['quando'], m) for v in c.get('versoes', []) or [])]
    ep = [x['id'] for x in ilha['epilogos'] if positivo(x['quando'], m)]
    if not depois and not ep: erro(f"marca solta: {m} não muda cena seguinte nem epílogo")
    elif not depois: so_epilogo.append(m)
    if not depois: aviso(f"marca {m}: sem versão em cena seguinte (só epílogo: {ep})")

# combos
for cb in ilha['combos']:
    for e in cb['edicoes']:
        if e not in edicoes: erro(f"combo {cb['id']}: edição inexistente {e}")
    es = [edicoes[e] for e in cb['edicoes'] if e in edicoes]
    for a, b in itertools.combinations(es, 2):
        if b['id'] in (a.get('fechado_por') or []): erro(f"combo {cb['id']}: {a['id']} e {b['id']} são incompatíveis")
    tot = sum(custo(e) for e in es)
    if not (0 < cb['desconto'] < tot): erro(f"combo {cb['id']}: desconto fora de faixa")
    if tot - cb['desconto'] > orc: erro(f"combo {cb['id']}: não cabe no orçamento ({tot - cb['desconto']} > {orc})")
    if not cb.get('epilogo'): erro(f"combo {cb['id']}: sem epílogo")

for x in ilha['epilogos']: confere_cond(x['quando'], f"epílogo {x['id']}")
if not (15 <= len(ilha['epilogos']) <= 25): erro(f"epílogos: {len(ilha['epilogos'])}, fora de 15..25")
CRIT = {'continuidade', 'arco', 'consequencia', 'plantio', 'ousadia'}
for x in ilha['pendencias']:
    confere_cond(x['quando'], f"pendência {x['id']}")
    if x['criterio'] not in CRIT: erro(f"pendência {x['id']}: critério")
    if not (-3 <= x['peso'] <= -1): erro(f"pendência {x['id']}: peso fora de -3..-1")
for x in ilha['creditos']:
    confere_cond(x['quando'], f"crédito {x['id']}")
    if x['criterio'] not in CRIT: erro(f"crédito {x['id']}: critério")
    if not (1 <= x['peso'] <= 3): erro(f"crédito {x['id']}: peso fora de 1..3")
for cr in ilha['criticos']:
    for i, f in enumerate(cr['frases']): confere_cond(f['quando'], f"crítico {cr['id']} frase {i}")

# ---------- texto ----------
def textos():
    for c in cenas:
        yield f"{c['id']}.titulo", c['titulo'], True
        yield f"{c['id']}.texto", c['texto'], True
        for i, v in enumerate(c.get('versoes', []) or []):
            yield f"{c['id']}.versao{i}", v['texto'], True
            yield f"{c['id']}.versao{i}.origem", v['origem'], True
        for e in c.get('edicoes', []) or []:
            yield f"{e['id']}.rotulo", e['rotulo'], True
            yield f"{e['id']}.previa", e['previa'], True
    for t in ilha['temporadas']:
        yield f"{t['id']}.titulo", t['titulo'], True
        yield f"{t['id']}.contexto", t['contexto'], True
    for cb in ilha['combos']:
        yield f"combo {cb['id']}.nome", cb['nome'], True
        yield f"combo {cb['id']}.epilogo", cb['epilogo'], True
    for x in ilha['epilogos']: yield f"epílogo {x['id']}", x['texto'], True
    for k in ('pendencias', 'creditos'):
        for x in ilha[k]: yield f"{k} {x['id']}", x['texto'], False
    for cr in ilha['criticos']:
        yield f"crítico {cr['id']}.nome", cr['nome'], False
        for i, f in enumerate(cr['frases']): yield f"crítico {cr['id']}.{i}", f['texto'], False

PROIB = [(r'—|–', 'travessão'), (r'\bchut\w*', 'chute'), (r'\bclaude\b', 'claude'), (r'\bia\b', 'ia'),
         (r'\bnão (é|era|são|foi)\b[^.;:?!]*, (é|era|são|foi|mas)\b', 'não é x, é y'), (r'\bmeta\b', 'meta')]
DENTRO = [(r'\btemporadas?\b', 'temporada'), (r'\bepisódios?\b', 'episódio'), (r'\bsérie\b', 'série'),
          (r'\broteiro\b', 'roteiro'), (r'\bcanon\w*', 'canon')]
def confere_texto(onde, t, dentro):
    if t != t.lower(): erro(f"{onde}: tem maiúscula")
    for rx, nome in PROIB:
        if re.search(rx, t): erro(f"{onde}: proibido ({nome}): {t[:70]}")
    if dentro:
        for rx, nome in DENTRO:
            if re.search(rx, t): erro(f"{onde}: fala de fora de hawkins ({nome})")
    if '  ' in t or t != t.strip(): erro(f"{onde}: espaço sobrando")
for onde, t, dentro in textos(): confere_texto(onde, t, dentro)
for c in cenas:
    for onde, t in [(c['id'], c['texto'])] + [(f"{c['id']} v{i}", v['texto']) for i, v in enumerate(c.get('versoes', []) or [])]:
        n = len(re.findall(r'[.!?](\s|$)', t))
        if n > 8: aviso(f"{onde}: {n} frases")

# ---------- crossover com a árvore ----------
ramos, linha_de, ordem = {}, {}, {}
for i, l in enumerate(arv['linhas']):
    for r in l['ramos']:
        if r['id'] in ramos: erro(f"árvore: ramo repetido {r['id']}")
        ramos[r['id']] = r; linha_de[r['id']] = l['id']; ordem[r['id']] = i
pares = {(x['marca'], x['ramo']) for x in ilha['arvore']}
if not (5 <= len(pares) <= 12): erro(f"arvore: {len(pares)} pares, fora de 5..12")
for m, r in pares:
    if m not in marcas: erro(f"arvore: marca inexistente {m}")
    if r not in ramos: erro(f"arvore: ramo inexistente {r}"); continue
    rr = ramos[r]; p = rr.get('precisa')
    if not (isinstance(p, dict) and m in p.get('marcas', [])): erro(f"arvore: ramo {r} não tem precisa.marcas com {m}")
    if not rr.get('oculto'): erro(f"arvore: ramo {r} não é oculto")
for rid, r in ramos.items():
    p = r.get('precisa')
    if isinstance(p, dict):
        if set(p) != {'marcas'}: erro(f"árvore {rid}: precisa em mapa só aceita marcas")
        for m in p.get('marcas', []):
            if (m, rid) not in pares: erro(f"árvore {rid}: marca {m} não listada em ilha.yaml/arvore")
        for k in ('eco', 'descricao', 'texto', 'fonte'):
            if not r.get(k): erro(f"árvore {rid}: sem {k}")
        if r.get('canone'): erro(f"árvore {rid}: ramo de marca não pode ser canone")
        if r.get('morto') and not r.get('epitafio'): erro(f"árvore {rid}: morto sem epitáfio")
        if not (0 <= r.get('tensao', -1) <= 3): erro(f"árvore {rid}: tensão")
        for k in ('texto', 'eco', 'descricao'): confere_texto(f"árvore {rid}.{k}", ' '.join(str(r[k]).split()), True)
    ids = (p if isinstance(p, list) else []) + (r.get('fechado_por') or [])
    for x in ids:
        if x not in ramos: erro(f"árvore {rid}: referência inexistente {x}")
        elif ordem[x] >= ordem[rid]: erro(f"árvore {rid}: {x} não é de linha anterior")
def ids_arv(q):
    return [x for k in CHAVES for x in (q or {}).get(k, [])]
for sec in ('epilogos', 'finais', 'conquistas', 'desafios'):
    for x in arv.get(sec, []):
        for i in ids_arv(x.get('quando')):
            if i not in ramos: erro(f"árvore {sec} {x['id']}: id inexistente {i}")
if base:
    bmin = {l['id']: min(r.get('tensao', 0) for r in l['ramos']) for l in base['linhas']}
    bids = {r['id'] for l in base['linhas'] for r in l['ramos']}
    for l in arv['linhas']:
        for r in l['ramos']:
            if r['id'] not in bids and r.get('tensao', 0) < bmin[l['id']]:
                erro(f"árvore {r['id']}: baixa o peso mínimo da linha {l['id']}")
    novos = sorted(set(ramos) - bids)
    sumiram = bids - set(ramos)
    if sumiram: erro(f"árvore: ramos apagados {sumiram}")
else:
    novos = []

# ---------- rotas típicas ----------
def aplica(eds):
    lig, gasto, ap = set(), 0, []
    for e in eds:
        ed = edicoes[e]
        fech = [f for f in (ed.get('fechado_por') or []) if f in ap]
        if fech: raise ValueError(f"{e} fechada por {fech}")
        if ed.get('precisa') and not vale(ed['precisa'], lig | set(ap)): raise ValueError(f"{e} sem o que precisa")
        ap.append(e); gasto += custo(ed); lig |= set(ed['liga'])
    for cb in ilha['combos']:
        if all(x in ap for x in cb['edicoes']): gasto -= cb['desconto']
    return lig | set(ap), gasto
def nota(lig):
    por = {c: 0 for c in sorted(CRIT)}; itens = []
    for x in ilha['pendencias'] + ilha['creditos']:
        if vale(x['quando'], lig): por[x['criterio']] += x['peso']; itens.append((x['peso'], x['id']))
    bruto = 5 + sum(por.values())
    return max(0, min(10, bruto)), bruto, por, itens

ROTAS = [
    ('canon intocado', []),
    ('só o combo do programa', ['e_exercito', 'e_gravidas', 'e_kali']),
    ('combo + pazes + billy e max', ['e_exercito', 'e_gravidas', 'e_kali', 'e_pazes', 'e_billy_max']),
    ('combo + nancy + luto', ['e_exercito', 'e_gravidas', 'e_kali', 'e_nancy_publica', 'e_luto']),
    ('tudo barato', ['e_hopper_conversa', 'e_hopper_enzo', 'e_hopper_alexei', 'e_will_ouvido', 'e_will_el', 'e_luto', 'e_pazes', 'e_max_el', 'e_jon_apoia', 'e_poder', 'e_kline']),
    ('barato escolhido a dedo', ['e_hopper_conversa', 'e_hopper_enzo', 'e_hopper_alexei', 'e_will_ouvido', 'e_luto', 'e_pazes', 'e_poder', 'e_max_el', 'e_lucas_max']),
    ('tudo sombrio (karen + billy, com luto)', ['e_morre_karen', 'e_billy_max', 'e_luto', 'e_kali', 'e_poder', 'e_hopper_alexei']),
    ('sombrio caprichado (irmãos + karen)', ['e_morre_karen', 'e_billy_max', 'e_billy_vive', 'e_luto', 'e_pazes_cedo', 'e_will_ouvido']),
    ('sombrio pesado (joyce + billy e max)', ['e_morre_joyce', 'e_billy_max', 'e_luto', 'e_kali', 'e_hopper_alexei']),
    ('sombrio descuidado', ['e_morre_joyce', 'e_billy_vive', 'e_kali', 'e_hopper_alexei']),
    ('mortes baratas e pontas soltas', ['e_morre_ted', 'e_kali', 'e_gravidas', 'e_billy_vive']),
    ('programa + resgate da kali', ['e_exercito', 'e_gravidas', 'e_kali', 'e_resgate_kali']),
    ('programa + resgate das grávidas', ['e_exercito', 'e_gravidas', 'e_kali', 'e_resgate_gravidas']),
    ('programa + os dois resgates', ['e_exercito', 'e_gravidas', 'e_kali', 'e_resgate_kali', 'e_resgate_gravidas']),
    ('kali + resgate, sem exército, com consertos', ['e_kali', 'e_resgate_kali', 'e_will_ouvido', 'e_luto', 'e_hopper_conversa', 'e_hopper_enzo', 'e_pazes']),
    ('grávidas + resgate + matéria da nancy', ['e_gravidas', 'e_resgate_gravidas', 'e_nancy_publica', 'e_jon_apoia', 'e_luto', 'e_will_ouvido']),
    ('kali + grávidas + os dois resgates, sem exército', ['e_kali', 'e_gravidas', 'e_resgate_kali', 'e_resgate_gravidas', 'e_will_ouvido']),
    ('só billy (irmãos) + pazes plantadas', ['e_billy_max', 'e_billy_vive', 'e_pazes_cedo', 'e_will_ouvido', 'e_luto', 'e_hopper_conversa', 'e_hopper_enzo']),
]
linhas = []
for nome, eds in ROTAS:
    try: lig, gasto = aplica(eds)
    except ValueError as ex: erro(f"rota '{nome}': {ex}"); continue
    if gasto > orc: erro(f"rota '{nome}': gasta {gasto}, orçamento {orc}")
    n, bruto, por, itens = nota(lig)
    eps_ = [x['id'] for x in ilha['epilogos'] if vale(x['quando'], lig)]
    for cr in ilha['criticos']:
        if not any(vale(f['quando'], lig) for f in cr['frases']): erro(f"rota '{nome}': crítico {cr['id']} fica sem frase")
    if eds and not eps_: erro(f"rota '{nome}': nenhum epílogo")
    linhas.append((nome, gasto, n, bruto, por, eps_[:4]))

# toda edição sozinha: tem frase de cada crítico e pelo menos um efeito visível
def previas(eid):
    # o mínimo aplicado antes: uma lista por alternativa do precisa
    q = edicoes[eid].get('precisa')
    if not q: return [[]]
    fixo = [marcas[x][0] if x in marcas else x for x in q.get('todos', [])]
    alts = [[marcas[x][0] if x in marcas else x] for x in q.get('algum', [])] or [[]]
    return [fixo + a for a in alts]
for eid, pre in [(e, p) for e in edicoes for p in previas(e)]:
    lig, gasto = aplica(pre + [eid])
    if gasto > orc: erro(f"edição {eid}: não cabe no orçamento com o que precisa ({gasto})")
    for cr in ilha['criticos']:
        if not any(vale(f['quando'], lig) for f in cr['frases']): erro(f"edição {eid} sozinha: crítico {cr['id']} sem frase")
    vis = [c['id'] for c in cenas if any(vale(v['quando'], lig) for v in c.get('versoes', []) or [])]
    if not vis: erro(f"edição {eid} sozinha: nenhuma cena muda")
    if not any(pos[c] > pos[cena_de[eid]] for c in vis) and not any(vale(x['quando'], lig) for x in ilha['epilogos']):
        erro(f"edição {eid} sozinha: nada depois dela muda")

print(f"cenas {len(cenas)} | edições {len(edicoes)} | marcas {len(marcas)} | versões {sum(len(c.get('versoes', []) or []) for c in cenas)}"
      f" | epílogos {len(ilha['epilogos'])} | pendências {len(ilha['pendencias'])} | créditos {len(ilha['creditos'])}"
      f" | frases de crítico {[len(c['frases']) for c in ilha['criticos']]} | ramos novos na árvore {novos}")
print("\nrotas típicas (nota = 5 + pesos, de 0 a 10):")
for nome, gasto, n, bruto, por, eps_ in linhas:
    det = ' '.join(f"{k[:5]}{v:+d}" for k, v in por.items())
    print(f"  {n:>2} (bruto {bruto:>3}) | gasto {gasto:>2} | {nome:<40} | {det} | epílogos {eps_}")
if avisos:
    print("\navisos:"); [print("  -", a) for a in avisos]
if erros:
    print(f"\n{len(erros)} ERRO(S):"); [print("  x", e) for e in erros]; sys.exit(1)
print("\nok: os dois yaml carregam, ids e marcas existem, toda edição é alcançável, combos e crossover fecham.")
