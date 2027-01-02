// Gerado por ferramentas/gera_mar.py a partir do index.html. Não edite aqui
const SPOTS=[
['Novo Campeche',-27.665,-48.4757,125,1,'',{c:1,f:[150,25,.18],g:1,lv:1,n:'Beach break aberto, melhor com ondulação de leste a sudeste e vento oeste ou noroeste. Com sudeste, a Ilha do Campeche pode tirar parte da força. Fica mexido com nordeste.'}],
['Riozinho',-27.6786,-48.4796,118,1,'',{c:1,g:1.1,lv:2,n:'Onda rápida e cavada, para quem tem mais experiência. Gosta de ondulação de sul e sudeste com vento oeste ou noroeste.'}],
['Palanque',-27.6936,-48.4826,112,1,'',{c:1,g:1,lv:0,n:'Começo da direita do Campeche, em frente à ilha, com parede mais manobrável. Funciona com sudeste forte e vento de oeste. Cuidado com a corrente.'}],
['Lomba do Sabão',-27.705,-48.4972,115,1,'',{c:1,f:[100,35,.25],g:.6,ne:.5,lv:0,n:'Costuma ficar menor e mais organizada. É a que melhor aguenta o vento nordeste. A ilha filtra a ondulação de leste. Com maré muito cheia, a onda fica gorda.'}],
['Morro das Pedras',-27.7176,-48.503,105,1,'',{c:1,g:1.05,lv:1,n:'Ganha mais tamanho com ondulação grande de sul e sudeste. Vento bom de sudoeste a noroeste. Fica mexido com nordeste.'}],
['Joaquina',-27.6292,-48.4489,140,1,'',{lv:1,n:'Onda potente e famosa, palco de campeonato. Tem laje rasa e muita gente na água.'}],
['Praia Mole',-27.6025,-48.4325,105,1,'',{lv:1,n:'Uma das mais constantes da ilha. Corrente forte e crowd o ano todo.'}],
['Galheta',-27.5935,-48.4275,100,1,'',{lv:1,n:'Onda forte e menos gente. Acesso por trilha a partir da Mole. É praia de nudismo.'}],
['Barra da Lagoa',-27.5618,-48.4286,70,.6,'',{lv:0,n:'Onda suave, com escolinhas de surf. Boa saída em dia de vento sul. Lota quando entra lestada.'}],
['Moçambique',-27.52,-48.4157,110,1,'',{lv:1,n:'Praia longa e pesada, com pouca gente. Evite deixar o carro sozinho.'}],
['Santinho',-27.458,-48.373,100,1,'',{lv:1,n:'Pode ter os melhores tubos do norte da ilha.'}],
['Ingleses',-27.4345,-48.392,60,.6,'',{lv:1,n:'Onda rápida, que quebra perto da areia. Boa com vento sul. Corrente com ondulação de leste.'}],
['Brava',-27.398,-48.4128,80,1,'',{lv:1,n:'Picos fortes, com tubos. Lota no verão.'}],
['Armação',-27.7485,-48.5005,75,.6,'',{lv:1,n:'Precisa de mar com tamanho, acima de 1 m. Paredes curtas e rápidas.'}],
['Matadeiro',-27.7566,-48.4967,70,.55,'',{lv:0,n:'Baía protegida do vento sul. Acesso a pé, por trilha entre as pedras.'}],
['Lagoinha do Leste',-27.7758,-48.4879,125,.9,'',{lv:1,n:'Segura mar grande e é pesada. Trilha de uns 40 minutos: não vá sozinho.'}],
['Açores',-27.7826,-48.524,165,1,'',{lv:1,n:'Olha para o sul e fica lisa com vento norte. A onda costuma fechar.'}],
['Solidão',-27.793,-48.534,155,1,'',{lv:1,n:'Quase sempre calma e pesada quando entra mar. Atenção às pedras do costão.'}],
['Naufragados',-27.834,-48.565,170,1,'',{lv:2,n:'Tubos rápidos e pesados. Só se chega de barco ou por trilha de uns 40 minutos.'}],
['Guarda do Embaú',-27.907,-48.585,125,1,'',{r:1,lv:1,n:'Fica em Palhoça. Esquerdas junto ao costão, perto da boca do rio, e algumas direitas. Cuidado com a corrente do rio na maré seca, pior depois de muita chuva.'}],
['Silveira',-28.04,-48.606,105,1,'',{r:1,lv:2,n:'Fica em Garopaba. Direita longa e forte, que corre ao lado do costão. A entrada na onda é difícil e perto das pedras. Costuma ter muita gente.'}],
['Ferrugem',-28.078,-48.628,112,1,'',{r:1,lv:1,n:'Fica em Garopaba. Uma das mais constantes da região, com direitas e esquerdas em fundo de areia.'}],
['Praia do Rosa',-28.13,-48.64,98,1,'',{r:1,lv:1,n:'Fica em Imbituba. Praia aberta, com direitas e esquerdas em fundo de areia.'}]].map(s=>(s[6]=s[6]||{},s));

const LV=[[.4,.9],[.7,1.5],[1.2,3]];
const R=Math.PI/180,cl=(x,a,b)=>Math.max(a,Math.min(b,x));let D={},st={level:1,meas:1,cal:{}};
const hr=s=>Math.round(Date.parse(s.slice(0,16)+':00Z')/36e5); // hora local como número inteiro
const nowH=()=>{const p=new Intl.DateTimeFormat('sv-SE',{timeZone:'America/Sao_Paulo',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).format(new Date());return Math.floor(Date.parse(p.replace(' ','T')+':00Z')/36e5)};
const lerp=(pts,h,ang)=>{let i=pts.findIndex(p=>p[0]>=h);if(i<0||(i===0&&pts[0][0]>h))return null;const b=pts[i],a=pts[Math.max(0,i-1)],k=b[0]===a[0]?0:(h-a[0])/(b[0]-a[0]);
 if(!ang)return a[1]+(b[1]-a[1])*k;const x=Math.cos(a[1]*R)*(1-k)+Math.cos(b[1]*R)*k,y=Math.sin(a[1]*R)*(1-k)+Math.sin(b[1]*R)*k;return(Math.atan2(y,x)/R+360)%360};

const col=(H,a)=>H.map((h,i)=>[h,a[i]]).filter(p=>p[1]!=null);
function build(m,wind){const o={},f=[['h'],['d',1],['p'],['w'],['sea']].map(([k,g])=>[k,col(m.H[k],m[k]),g]),W=[1,2,3].map(j=>wind.map(x=>[x[0],x[j]]));
 const a=m.H.h[0],z=m.H.h.at(-1);for(let h=a;h<=z;h++){const r={};for(const[k,pts,g]of f)r[k]=lerp(pts,h,g);r.vd=lerp(W[0],h,1);r.vs=lerp(W[1],h);r.air=lerp(W[2],h);if(r.vs!=null)r.vs*=3.6;if(r.h!=null&&r.vs!=null&&r.p!=null&&r.d!=null)o[h]=r}return o}

async function live(s){const get=async u=>{const r=await fetch(u,{signal:AbortSignal.timeout(12000)});if(!r.ok)throw Error(r.status);return r.json()};
 const[m,w]=await Promise.all([get(`https://marine-api.open-meteo.com/v1/marine?latitude=${s[1]}&longitude=${s[2]+.04}&hourly=wave_height,wave_direction,wave_period,sea_surface_temperature,sea_level_height_msl,wind_wave_height,wind_wave_period,wind_wave_direction,swell_wave_height,swell_wave_period,swell_wave_direction,secondary_swell_wave_height,secondary_swell_wave_period,secondary_swell_wave_direction&timezone=America%2FSao_Paulo&forecast_days=7`),get(`https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=${s[1].toFixed(2)}&lon=${s[2].toFixed(2)}`)]);
 const q=m.hourly,T=q.time.map(hr),rn={};for(const x of w.properties.timeseries){const h=hr(x.time)-3,k=((h%24)+24)%24,a=x.data.next_1_hours,v=(a||x.data.next_6_hours)?.details?.precipitation_amount;if(v!=null&&(a?k>=6&&k<18:k>=3&&k<18)){const d=Math.floor(h/24);rn[d]=(rn[d]||0)+v}}const out=build({h:q.wave_height,d:q.wave_direction,p:q.wave_period,w:q.sea_surface_temperature,sea:q.sea_level_height_msl,H:{h:T,d:T,p:T,w:T,sea:T}},w.properties.timeseries.map(x=>{const d=x.data.instant.details;return[hr(x.time)-3,d.wind_from_direction,d.wind_speed,d.air_temperature]}));T.forEach((h,i)=>{if(!out[h])return;const l=['wind_wave','swell_wave','secondary_swell_wave'].map((k,j)=>[q[k+'_height']?.[i],q[k+'_period']?.[i],q[k+'_direction']?.[i],j===0]).filter(a=>a[0]>.05&&a[1]>0&&a[2]!=null);if(l.length)out[h].q=l});out.rain=rn;out.tide=col(T,q.sea_level_height_msl);return out}

const trem=(h,p,d,s)=>h*cl(.55+.05*p,.7,1.3)*Math.sqrt(Math.max(.12,Math.cos((d-s[3])*R)))*(s[6].f?1-s[6].f[2]*Math.exp(-(((d-s[6].f[0])/s[6].f[1])**2)):1);
const face=(r,s)=>{const q=r.q,e=q?Math.sqrt(q.reduce((t,a)=>t+a[0]**2,0)):0,f=e>.1?Math.sqrt(q.reduce((t,a)=>t+(trem(a[0],a[1],a[2],s)*(a[3]?cl(.35+.11*a[1],.5,1):1))**2,0))*cl(r.h/e,.9,1.25):trem(r.h,r.p,r.d,s);return f*(s[6].g||1)*(st.cal[s[0]]||1)};
const wv=(r,s)=>r.vs*(s[4]<1&&Math.cos((r.vd-180)*R)>.6?s[4]:s[6].ne&&Math.cos((r.vd-45)*R)>.6?s[6].ne:1);
const rel=(r,s)=>Math.cos((r.vd-s[3])*R);
const kind=(r,s)=>{const c=rel(r,s);return wv(r,s)<7?'Quase sem vento':c<-.5?'Terral':c>.5?'Maral':'Lateral'};
function parts(r,s){const f=face(r,s),[a,b]=LV[st.level],v=wv(r,s),z=f<a?cl(1-(a-f)/a*1.4,0,1):f>b?cl(1-(f-b)/b*1.5,0,1):1,w=cl(1-v*(rel(r,s)+1.1)/2.1/28-Math.max(0,v-35)/40,0,1);return{z,w,p:cl((r.p-5)/7,0,1),k:1-.2*Math.max(0,(s[6].lv||0)-st.level)}}
function score(r,s){const a=parts(r,s);return 10*(.4*a.z+.35*a.w+.25*a.p)*a.k}
const DIR=['N','NNE','NE','ENE','L','ESE','SE','SSE','S','SSO','SO','OSO','O','ONO','NO','NNO'],dir=d=>DIR[Math.round(d/22.5)%16];
const n1=x=>x.toFixed(1).replace('.',','),size=f=>{f*=st.meas;const a=n1(f*.85),b=n1(f*1.15);return a===b?a+' m':`${a} a ${b} m`};
const hh=h=>String(((h%24)+24)%24).padStart(2,'0')+'h',dn=(d,o)=>new Intl.DateTimeFormat('pt-BR',{timeZone:'UTC',...o}).format(new Date(d*864e5));
function best(d,s){let b=null;for(let h=d*24+5;h<=d*24+16;h++){if(h+2<nowH()||(h<nowH()&&nowH()<=d*24+16))continue;const a=[D[h],D[h+1],D[h+2]];if(a.some(x=>!x))continue;const v=a.reduce((t,r)=>t+score(r,s),0)/3;if(!b||v>b.v+.001)b={h,v,r:a[1]}}return b}
const slug=n=>n.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,'-');
const com=(d,n)=>{D=d;st.level=n};
export const melhor=(d,dia,s,n)=>{com(d,n);return best(dia,s)};
export const notaDe=(d,r,s,n)=>{com(d,n);return score(r,s)};
export{SPOTS,live,face,kind,dir,n1,hh,size,slug,nowH};
