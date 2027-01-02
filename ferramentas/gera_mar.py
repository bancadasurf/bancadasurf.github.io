"""Tira do index.html a conta da previsão e grava em ferramentas/mar.mjs, que o alerta do servidor usa. Assim a nota é a mesma nos dois."""
import pathlib,re
R=pathlib.Path(__file__).resolve().parent.parent;s=(R/'index.html').read_text(encoding='utf-8');L=s.split('\n')
def linha(c):
    l=[x for x in L if x.startswith(c)];assert len(l)==1,(c,len(l));return l[0]
def ate(a,b):i=s.index(a);return s[i:s.index(b,i)]
p=[ate('const SPOTS=[','// câmeras: y ='),linha('const LV='),"const R=Math.PI/180,cl=(x,a,b)=>Math.max(a,Math.min(b,x));let D={},st={level:1,meas:1,cal:{}};",linha('const hr='),linha('const nowH='),ate('const lerp=','const col='),linha('const col='),ate('function build(','function snap('),ate('async function live(','let RAIN=')]
p+=[linha(c) for c in('const trem=','const face=','const wv=','const rel=','const kind=','function parts(','function score(','const DIR=','const n1=','const hh=','function best(')]
t='// Gerado por ferramentas/gera_mar.py a partir do index.html. Não edite aqui\n'+'\n'.join(p)+'''
const slug=n=>n.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/[^a-z0-9]+/g,'-');
const com=(d,n)=>{D=d;st.level=n};
export const melhor=(d,dia,s,n)=>{com(d,n);return best(dia,s)};
export const notaDe=(d,r,s,n)=>{com(d,n);return score(r,s)};
export{SPOTS,live,face,kind,dir,n1,hh,size,slug,nowH};
'''
(R/'ferramentas/mar.mjs').write_text(t.replace('const hh=h=>String(((h%24)+24)%24).padStart(2,\'0\')+\'h\',dn=',"const hh=h=>String(((h%24)+24)%24).padStart(2,'0')+'h',dn="),encoding='utf-8')
