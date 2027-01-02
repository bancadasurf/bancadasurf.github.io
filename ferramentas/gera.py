#!/usr/bin/env python3
"""Gera as páginas de cada praia a partir do index.html. Rodar sempre que o index.html mudar: python3 ferramentas/gera.py"""
import re,json,math,subprocess,pathlib,html,datetime,unicodedata,importlib.util
R=pathlib.Path(__file__).resolve().parent.parent;U='https://bancadasurf.com.br/'
m=importlib.util.spec_from_file_location('g',R/'ferramentas/modelo-guia.py');G=importlib.util.module_from_spec(m);m.loader.exec_module(G)
src=re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>','',(R/'index.html').read_text(encoding='utf-8'))
bloco=lambda a,b:src[src.index(a):src.index(b,src.index(a))]
js=bloco('const SPOTS=','// câmeras: y =')+bloco('const LU=','// registro do dia')+bloco('const FX=','const LV=')
js=("const M='';" if 'const M=' not in js else '')+js+';console.log(JSON.stringify({SPOTS,FX,CAMS}))'
D=json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True,check=True).stdout);S,FX,CAMS=D['SPOTS'],D['FX'],D['CAMS']
slug=lambda n:re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFD',n.lower()).encode('ascii','ignore').decode()).strip('-')
V={'N':'norte','NE':'nordeste','L':'leste','SE':'sudeste','S':'sul','SO':'sudoeste','O':'oeste','NO':'noroeste'}
junta=lambda l:l[0] if len(l)==1 else ', '.join(l[:-1])+' e '+l[-1]
def rumos(t):
    t=t.split('ideal ')[-1].replace(' e ',', ') if 'ideal ' in t else t
    t=re.sub(r'\b(NE|SE|SO|NO|N|L|S|O)\b',lambda k:V[k[1]],t)
    a=[x.strip() for x in t.split(',')]
    return t if ' a ' in t or ' e ' in t else junta(a)
olha=lambda g:['norte','nor-nordeste','nordeste','leste-nordeste','leste','leste-sudeste','sudeste','sul-sudeste','sul'][round(g/22.5)]
def km(a,b):
    f=math.radians;x=math.sin(f(b[1]-a[1])/2)**2+math.cos(f(a[1]))*math.cos(f(b[1]))*math.sin(f(b[2]-a[2])/2)**2
    return 12742*math.asin(math.sqrt(x))
e=html.escape
link=lambda s,x='':f'<a href="{U}{slug(s)}/">{e(s)}{x}</a>'
def chips(s,n=6):return '<nav class="pl" aria-label="Praias perto">'+''.join(link(o[0],f"<small>{km(s,o):.1f}".replace('.',',')+' km</small>') for o in sorted((o for o in S if o[0]!=s[0]),key=lambda o:km(s,o))[:n])+f'<a href="{U}">Todas as praias</a></nav>'
LV=['iniciante','intermediário','avançado']
def camera(s):
    if s[6].get('r'):return 'Ainda não temos câmera desta praia. Quem está lá pode contar como está o mar em <b>Como tá aí?</b>, no alto desta página.'
    c=[c for c in CAMS.values() if c['n']==s[0] and not c.get('p')]
    if c:return f'Tem câmera ao vivo e grátis {G.NOMES[s[0]][0]}. Ela fica na aba <b>Ao vivo</b>, aqui em cima.'
    if any(c['n']==s[0] for c in CAMS.values()):return 'Aqui só existe câmera paga. Na aba <b>Ao vivo</b> você abre a câmera grátis mais perto.'
    return 'Ainda não há câmera grátis nesta praia. Na aba <b>Ao vivo</b> você abre a câmera grátis mais perto.'
def guia(s):
    n,(em,_)=s[0],G.NOMES[s[0]];x=(FX.get(n) or [])+['']*4;lv=s[6].get('lv',0)
    f=[('Ondulação boa',rumos(x[0]).capitalize()),('Vento bom',rumos(x[1]).capitalize()),('Tamanho',x[2]),('Maré e fundo',x[3]),('Nível mínimo',LV[lv].capitalize()),('A praia olha para',olha(s[3]).capitalize())]
    return f'''<section id="guiap"><h2>Surf {em}: como funciona</h2><p>{e(s[6]['n'])}</p><dl id="fxp">{''.join(f'<div><dt>{a}</dt><dd>{e(b)}</dd></div>' for a,b in f if b)}</dl>
<h3>Qual a melhor hora para surfar hoje?</h3><p>Olhe o botão <b>Melhor</b>, no alto da página: ele mostra as 3 horas seguidas com a melhor combinação de tamanho, vento e período {em}. Mais abaixo, a previsão aparece hora a hora, com a cor do vento. Azul é vento fraco, amarelo já mexe o mar e vermelho é forte.</p>
<h3>Dá para ver o mar agora?</h3><p>{camera(s)}</p>
<h3>Outras praias perto</h3><p class="soft">Distância em linha reta. Se aqui não estiver bom, compare.</p>{chips(s)}</section>'''
def guiacamp():
    c=[s for s in S if s[6].get('c')]
    return f'''<section id="guiap"><h2>Surf no Campeche, pico a pico</h2><p>O Campeche é uma praia comprida, e a onda muda bastante de uma ponta à outra. Por isso a previsão aqui é separada em cinco picos. A Ilha do Campeche, bem em frente, também filtra parte da ondulação em alguns deles.</p>
{''.join(f"<h3>{link(s[0])}</h3><p>{e(s[6]['n'])} Nível mínimo: {LV[s[6].get('lv',0)]}.</p>" for s in c)}
<h3>Qual pico escolher hoje?</h3><p>Troque o pico no alto da página ou abra a aba <b>Praias</b>, que mostra os cinco lado a lado com a nota de cada um.</p><nav class="pl" aria-label="Mais praias">{link('Joaquina')}{link('Armação')}{link('Matadeiro')}<a href="{U}">Todas as praias</a></nav></section>'''
def guiafloripa():
    lis=''.join(f'<h3>{t}</h3><nav class="pl" aria-label="{t}">'+(f'<a href="{U}campeche/">Campeche</a>' if k=='sul' else '')+''.join(link(n) for n in G.REGIAO[k])+'</nav>' for k,t in (('sul','Sul da ilha'),('leste','Leste da ilha'),('norte','Norte da ilha'),('litoral','Litoral sul, fora da ilha')))
    return f'''<section id="guiap"><h2>Previsão do mar e das ondas em Floripa</h2><p>Aqui você vê como está o mar em Florianópolis hoje e nos próximos dias: tamanho das ondas na praia, vento, período, maré e temperatura da água. Cada praia tem a sua previsão, porque o mesmo swell chega de um jeito na Joaquina e de outro no Campeche ou na Barra da Lagoa. Escolha a sua:</p>{lis}</section>'''
def pagina(pico,caminho,titulo,desc,h1,corpo,ld,og,area=''):
    t=src.replace('data-pico=""',f'data-pico="{e(pico)}"'+(f' data-area="{area}"' if area else ''))
    t=t.replace('<meta charset="utf-8">','<meta charset="utf-8"><base href="/">',1)
    t=re.sub(r'<title>.*?</title>',f'<title>{e(titulo)}</title>',t,count=1);t=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{e(desc)}">',t,count=1);t=re.sub(r'<meta name="claude:search"[^>]*>\n?','',t,count=1)
    t=t.replace(f'<link rel="canonical" href="{U}">',f'<link rel="canonical" href="{U}{caminho}/">').replace(f'<meta property="og:url" content="{U}">',f'<meta property="og:url" content="{U}{caminho}/">')
    t=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda k:k[1]+e(h1+' | Bancada'),t,count=1);t=re.sub(r'(<meta property="og:description" content=")[^"]*',lambda k:k[1]+e(desc),t,count=1);t=t.replace('og/floripa.jpg',f'og/{og}.jpg')
    t=re.sub(r'<script type="application/ld\+json">.*?</script>','<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>',t,count=1)
    t=re.sub(r'<h1 id="h1">.*?</h1>',f'<h1 id="h1">{e(h1)}</h1>',t,count=1);t=poe(t,corpo);assert t.count(h1)>=1 and '<base' in t
    d=R/caminho;d.mkdir(exist_ok=True);(d/'index.html').write_text(t,encoding='utf-8')
def poe(t,corpo):return re.sub(r'(?:<!--GUIA-->|<section id="guiap">.*?</section><!--/GUIA-->)',lambda _:corpo+'<!--/GUIA-->',t,count=1,flags=re.S)
def ld(nome,cam,desc,a=None,nome_s=''):
    g=[{'@type':'WebPage','@id':U+cam+'/','url':U+cam+'/','name':'Previsão de surf: '+nome,'description':desc,'inLanguage':'pt-BR','isPartOf':{'@type':'WebSite','name':'Bancada','url':U}},{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Florianópolis','item':U},{'@type':'ListItem','position':2,'name':nome,'item':U+cam+'/'}]}]
    if a:g[0]['about']={'@type':'Beach','name':nome,'address':{'@type':'PostalAddress','addressLocality':G.CIDADE.get(nome_s,'Florianópolis'),'addressRegion':'SC','addressCountry':'BR'},'geo':{'@type':'GeoCoordinates','latitude':a[0],'longitude':a[1]}}
    return {'@context':'https://schema.org','@graph':g}
SB='https://qajxuqkpbbvyunxpbacg.supabase.co'
def trava(t):
    """Trava de segurança: o navegador só roda o script da própria página (pela impressão digital dele) e só fala com os serviços da lista"""
    import hashlib,base64
    t=re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n?','',t)
    h=' '.join("'sha256-"+base64.b64encode(hashlib.sha256(x.encode()).digest()).decode()+"'" for x in re.findall(r'<script>(.*?)</script>',t,re.S));assert h
    c="; ".join(["default-src 'self'",f"script-src 'self' {h} https://accounts.google.com/gsi/client","style-src 'self' 'unsafe-inline' https://accounts.google.com/gsi/style",f"img-src 'self' data: blob: https://tiles.maps.eox.at {SB}",f"media-src 'self' blob: {SB}",f"connect-src 'self' blob: data: {SB} https://marine-api.open-meteo.com https://api.met.no https://accounts.google.com/gsi/","frame-src https://www.youtube-nocookie.com https://www.deolhonomar.com.br https://www.instagram.com https://accounts.google.com/gsi/","object-src 'none'","base-uri 'self'","form-action 'self'"])
    return t.replace('<meta charset="utf-8">','<meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="'+c+'">',1)
if __name__=='__main__':
    src=poe(src,guiafloripa());(R/'index.html').write_text(src,encoding='utf-8');urls=[''];cartoes=[('floripa','Previsão de surf em Florianópolis','Ondas, vento e maré em 23 praias')]
    for s in S:
        em,nome=G.NOMES[s[0]];c=slug(s[0]);free=any(k['n']==s[0] and not k.get('p') for k in CAMS.values())
        desc=f'Como está o mar {em} hoje: tamanho das ondas, vento, maré e melhor hora para surfar, hora a hora e nos próximos dias.'+(' Com câmera ao vivo.' if free else '')
        pagina(s[0],c,f'Previsão de surf {em} hoje: ondas, vento e maré | Bancada',desc,f'Previsão de surf {em}',guia(s),ld(nome,c,desc,s[1:3],s[0]),c);urls.append(c+'/');cartoes.append((c,f'Previsão de surf {em}','Ondas, vento e maré'+('' if s[6].get('r') else ' em Floripa')))
    desc='Como está o mar no Campeche hoje: ondas, vento, maré e melhor hora para surfar em cinco picos, do Novo Campeche ao Morro das Pedras.'
    pagina('Palanque','campeche','Previsão de surf no Campeche hoje: ondas, vento e maré | Bancada',desc,'Previsão de surf no Campeche',guiacamp(),ld('Praia do Campeche','campeche',desc,[-27.6936,-48.4826]),'campeche','campeche');urls.append('campeche/');cartoes.append(('campeche','Previsão de surf no Campeche','Cinco picos, cada um com a sua nota'))
    for f in [R/'index.html']+[R/u/'index.html' for u in urls if u]:f.write_text(trava(f.read_text(encoding='utf-8')),encoding='utf-8')
    hoje=datetime.date.today().isoformat()
    (R/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{U}{u}</loc><lastmod>{hoje}</lastmod></url>\n' for u in urls+['privacidade.html'])+'</urlset>\n',encoding='utf-8')
    (R/'ferramentas/cartoes.json').write_text(json.dumps(cartoes,ensure_ascii=False,indent=0),encoding='utf-8');print(len(urls),'páginas')
