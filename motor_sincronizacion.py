def blindar_pureza_h1(items):
    nicho_ok = {'XERJOFF','CREED','PARFUMS DE MARLY','TOM FORD','MONTALE','MANCERA','INITIO PARFUMS','INITIO PARFUMS PRIVES','KILIAN','MAISON FRANCIS KURKDJIAN','ROJA DOVE','ROJA PARFUMS','AMOUAGE','NISHANE','GIARDINI DI TOSCANA','KAYALI','PARFUM THE LAB'}
    for x in items:
        c = (x.get('c') or '').upper()
        if x.get('l') == 'Nicho' and c not in nicho_ok:
            x['l'] = 'Árabe'
        if x.get('l') == 'Árabe' and x.get('cl') == 1:
            x['cl'] = 0
        if x.get('a') != 0:
            x['t10'] = 0
            x['mv'] = 0
            x['cl'] = 0

import time
import math
import os,sys,json,re,math,time
from urllib.request import urlopen,Request
def m5a(v):return int(math.ceil(v/5.0)*5)
def m5c(v):return int(round(v/5.0)*5)
def relleno(tit,tip,tag):
 t=(tit+' '+tip+' '+tag).upper()
 bad=('AAA','ECONOMICO','ECONÓMICO','REPLICA','RÉPLICA','IMITACION','GENERICO','AROMA SIMILAR','SIMILAR A','MYSTICAL','LOVALI','PINK IN SWEET','SOLETHIA','BURPHRISE','6AM REBEL','1.5ML','2ML','3ML','5ML','7.5ML','8ML','10ML','12ML','15ML','20ML','25ML','30ML','MLX','3X50','2X50','X2PCS','X3PCS','X4PCS','X5PCS','250ML','170G','VIAL','DECANT','DECAN','MINI','MUESTRA','SAMPLE','DE ACEITE','ROLL ON','ROLL-ON','NEW BRAND','NICKELODEON','AIR VAL','DISNEY','MARVEL','BARBIE','ZARA','CYZONE','ESIKA','LBEL','YANBAL','NATURA','AVON','FULLER','JAFRA','MARY KAY','VICTORIA SECRET','BATH & BODY','SPLASH','BODY MIST','MIST','SPRAY CORPORAL','BODY SPRAY','CREMA','CREAM','DESODORANTE','DEODORANT','TRATAMIENTO','CAPILAR','ACONDICIONADOR','ENJUAGUE','SHAMPOO','JABON','PARA NIÑAS','PARA NINOS','SABANA','CORTINA','ALMOHADA','EDREDON','TOALLA','COJIN','MANTA','FUNDA','COLCHA','HOME','BENELI','RELOJ','LENTES','GAFAS','MOCHILA','CARTERA','BOLSO','BILLETERA','ZAPATO','TENIS','ROPA','CAMISA','PANTALON','ALFOMBRA','TAPETE','VELA','DIFUSOR','AMBIENTADOR')
 if any(b in t for b in bad):return True
 m=re.search(r'(\d+(?:\.\d+)?)\s*ML',t)
 if m:
  return float(m.group(1))<=30.0
 perf=('EDP','EDT','PARFUM','COLOGNE','PERFUME','FRAGANCIA','ELIXIR','EXTRAIT','TESTER','ESTUCHE','SET ')
 return not any(p in t for p in perf)
def norm(n):
 x=re.sub(r'[^A-Z0-9\s]',' ',n.upper())
 return re.sub(r'\s+',' ',x).strip()
def lafe():
 out,pg,s=list(),1,chr(47)
 b='https:'+s+s+'tienda'+'lafe.com'+s
 u=b+'products.json?limit=250&page='
 h={'User-Agent':'Mozilla/5.0','Accept':'application/json'}
 while pg<=35:
  try:
   r=urlopen(Request(u+str(pg),headers=h),timeout=12)
   d=json.loads(r.read().decode('utf-8'))
  except Exception:break
  lt=d.get('products',list())
  if not lt:break
  out.extend(lt);pg+=1;time.sleep(0.4)
 return out
def linea_c(v,t):
 x=v.upper()
 ar=('LATTAFA','ARMAF','AFNAN','AL HARAMAIN','RASASI','SWISS ARABIAN','ORIENTICA','MAISON ALHAMBRA','FRAGRANCE WORLD','PARIS CORNER','GULF ORCHID','REYANE TRADITION','ARD AL ZAAFARAN','ZIMAYA','KAAF','BHARARA','DUMONT','KHADLAJ')
 if any(a in x for a in ar):return 'ARABE'
 ni=('CREED','PARFUMS DE MARLY','MANCERA','MONTALE','XERJOFF','NISHANE','BYREDO','LE LABO','MAISON FRANCIS KURKDJIAN','TOM FORD','AMOUAGE','INITIO','TIZIANA TERENZI','KILIAN','ROJA','BOND NO 9','MEMO PARIS','SOSPIRO')
 if any(n in x for n in ni):return 'NICHO'
 return 'DISENADOR'
def calc(k,lin,ven,plf):
 k,v=int(round(k)),ven.upper()
 if lin=='ARABE':m,p=m5c(k+100),m5c(k+395)
 elif lin=='NICHO':m=m5c(k+200);ps=m5c(k+495);p=m5c(plf-10) if plf>ps else ps
 else:
  m=m5c(k+50) if(k<700 and('ADIDAS'in v or 'CUBA'in v))else(m5c(k+75) if(k<700 and any(z in v for z in('ANTONIO BANDERAS','NAUTICA','BENETTON','PERRY ELLIS','GUESS','PARIS HILTON')))else m5c(k+150))
  ps=m5c(k+395);p=m5c(plf-10) if plf>ps else ps
 return p,m5a(k+((p-k)*0.5)),m
def recalcular_top_semana(items):
    for it in items:
        it.pop('t10', None)
        it.pop('rk10', None)
    disp = [it for it in items if int(it.get('a', 0)) == 0]
    def es_arabe(x):
        ln = (x.get('l') or '').upper()
        return 'ARAB' in ln or 'ÁRAB' in ln
    arabes = [x for x in disp if es_arabe(x)]
    diseno = [x for x in disp if not es_arabe(x)]
    clave = lambda x: (int(x.get('fc', 0)), 1 if x.get('o')==1 else 0, 1 if x.get('tr')==1 else 0, 1 if x.get('mv')==1 else 0)
    arabes.sort(key=clave, reverse=True)
    diseno.sort(key=clave, reverse=True)
    def tomar_6(lista):
        res, marcas = [], set()
        for it in lista:
            if len(res) >= 6: break
            mc = (it.get('c') or '').strip().upper()
            if mc and mc not in marcas:
                res.append(it)
                marcas.add(mc)
        for it in lista:
            if len(res) >= 6: break
            if it not in res:
                res.append(it)
        return res
    top_a, top_d = tomar_6(arabes), tomar_6(diseno)
    elegidos = []
    for i in range(6):
        if i < len(top_a): elegidos.append(top_a[i])
        if i < len(top_d): elegidos.append(top_d[i])
    for rk, it in enumerate(elegidos, 1):
        it['t10'] = 1
        it['rk10'] = rk
    return elegidos

def main():
 modo=sys.argv.pop(1) if len(sys.argv)>1 else 'escanear'
 a,d=open('datos.js',encoding='utf-8').read().split('=',1)
 items=json.loads(d.strip().rstrip(';'))
 if modo=='descartar':
  if not(os.path.exists('aprobados.json') and os.path.exists('pendientes.json')):return
  apr=json.load(open('aprobados.json',encoding='utf-8'))
  pend=json.load(open('pendientes.json',encoding='utf-8'))
  sids=set(str(x).strip() for x in apr.get('ids',list()) if str(x).strip())
  pend.update({'cambios':list(c for c in pend.get('cambios',list()) if str(c.get('id') or c.get('n') or '').strip() not in sids)})
  json.dump(pend,open('pendientes.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
  return
 if modo=='aplicar':
  if not(os.path.exists('aprobados.json') and os.path.exists('pendientes.json')):return
  apr=json.load(open('aprobados.json',encoding='utf-8'))
  pend=json.load(open('pendientes.json',encoding='utf-8'))
  sids,ped=set(str(x).strip() for x in apr.get('ids',list()) if str(x).strip()),apr.get('precios',dict())
  mp=dict((str(i.get('id') or i.get('n') or '').strip(),i) for i in items)
  mx=max((int(i.get('id',0)) for i in items if str(i.get('id','')).isdigit()),default=0)
  for c in pend.get('cambios',list()):
   cid=str(c.get('id') or c.get('n') or '').strip()
   if not cid or cid not in sids:continue
   tp=c.get('tipo','')
   if tp=='NUEVO':
    mx+=1;pf=int(ped.get(cid,c.get('p_sug',0)));kf=int(c.get('k_nuevo',0))
    items.append({'id':mx,'n':c.get('n',''),'c':c.get('c',''),'l':c.get('l','DISENADOR'),'i':c.get('i',''),'k':kf,'p':pf,'s':m5a(kf+((pf-kf)*0.5)),'m':int(c.get('m_sug',0)),'a':0,'w':1,'o':0,'fc':int(time.time())})
   elif cid in mp:
    it=mp.get(cid)
    if tp=='DISP':it.update({'fc':int(time.time()),'a':int(c.get('a_nuevo',0))})
    elif tp in('SUBIO','BAJO','OFERTA'):
     kf=int(c.get('k_nuevo',it.get('k',0)));pf=int(ped.get(cid,c.get('p_sug',it.get('p',0))));sf=m5a(kf+((pf-kf)*0.5));mf=int(c.get('m_sug',it.get('m',0)))
     ka_v=int(c.get('k_ant',it.get('k',kf)));df_k=kf-ka_v
     pa_v=int(c.get('p_ant',it.get('p',pf)));sv_v=pf-pa_v
     it.update({'fc':int(time.time()),'av':df_k,'k':kf,'p':pf,'s':sf,'m':mf,'sv':sv_v,'o':0,'w':0})
     if tp=='SUBIO':it.update({'o':0,'ds':0,'dm':0,'df':abs(df_k),'av':abs(df_k),'sv':abs(sv_v) if sv_v!=0 else 1})
     elif tp in ('BAJO','OFERTA'):it.update({'o':0,'df':abs(df_k),'av':-abs(df_k),'sv':-abs(sv_v) if sv_v!=0 else -1})
     elif sv_v>0:it.update({'d':abs(sv_v),'ds':max(0,int(c.get('s_ant',sf))-sf),'dm':max(0,int(c.get('m_ant',mf))-mf),'df':abs(int(c.get('diff',0)))})
  blindar_pureza_h1(items)
  recalcular_top_semana(items)
  open('datos.js','w',encoding='utf-8').write(a+'='+json.dumps(items,ensure_ascii=False,separators=(',',':'))+';\n')
  pend.update({'cambios':list(c for c in pend.get('cambios',list()) if str(c.get('id') or c.get('n') or '').strip() not in sids)})
  json.dump(pend,open('pendientes.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
  return
 vivo=dict()
 for pr in lafe():
  tit,ven,ptp=pr.get('title',''),pr.get('vendor',''),pr.get('product_type','')
  tg=','.join(pr.get('tags',list())) if isinstance(pr.get('tags'),list) else str(pr.get('tags',''))
  if relleno(tit,ptp,tg):continue
  imgs=pr.get('images',list());imu=imgs.pop(0).get('src','') if imgs else ''
  for v in pr.get('variants',list()):
   vt=v.get('title','');fn=tit if(not vt or vt=='Default Title')else(tit+' - '+vt)
   if relleno(fn,ptp,tg):continue
   pc,cp=float(v.get('price') or 0),float(v.get('compare_at_price') or 0)
   if pc<=100:continue
   of=cp>pc;vivo.update({norm(fn):{'n':fn.upper(),'c':ven.upper(),'i':imu,'k':int(round(pc if of else pc/1.25)),'p_lafe':int(round(cp if of else pc)),'oferta':of,'a':0 if v.get('available',True) else 1}})
 cmb,ex=list(),set()
 for it in items:
  cl=norm(it.get('n',''));ex.add(cl)
  if cl not in vivo:continue
  lv=vivo.get(cl);iid,ka,kn=str(it.get('id') or it.get('n') or '').strip(),int(it.get('k',0)),int(lv.get('k',0));lin=it.get('l',linea_c(it.get('c',''),it.get('n','')))
  if int(it.get('a',0))!=int(lv.get('a',0)):cmb.append({'id':iid,'tipo':'DISP','n':it.get('n',''),'c':it.get('c',''),'l':lin,'i':it.get('i',''),'a_nuevo':int(lv.get('a',0)),'detalle':'Agotado en La Fe' if lv.get('a')==1 else 'Disponible de nuevo'})
  if ka>0 and kn>0:
   df=kn-ka
   if abs(df)/float(ka)>0.40:continue
   if df>=20:
    ps,ss,ms=calc(kn,lin,it.get('c',''),lv.get('p_lafe',0))
    cmb.append({'id':iid,'tipo':'SUBIO','n':it.get('n',''),'c':it.get('c',''),'l':lin,'i':it.get('i',''),'k_ant':ka,'k_nuevo':kn,'diff':df,'p_ant':it.get('p',0),'p_sug':ps,'s_sug':(math.ceil((kn+250)/5)*5 if 'arabe' in str(lin).lower() else math.ceil((kn*1.145)/5)*5),'m_sug':(math.ceil((kn+120)/5)*5 if 'arabe' in str(lin).lower() else math.ceil((kn*1.05)/5)*5)})
   elif df<=-100:
    pa,rb=int(it.get('p',0)),abs(df);pof=150 if pa>=1600 else 100
    if rb<pof:continue
    d50=m5c(rb*0.5)
    cmb.append({'id':iid,'tipo':'OFERTA','n':it.get('n',''),'c':it.get('c',''),'l':lin,'i':it.get('i',''),'k_ant':ka,'k_nuevo':kn,'diff':df,'rebaja_lafe':rb,'p_ant':pa,'s_ant':it.get('s',0),'m_ant':it.get('m',0),'p_sug':max(kn+100,pa-d50),'s_sug':max(kn+50,int(it.get('s',0))-d50),'m_sug':max(kn+25,int(it.get('m',0))-d50)})
 casas_ok=set(norm(i.get('c','')) for i in items if i.get('c'))
 ix=1
 for cl,lv in vivo.items():
  if cl in ex or lv.get('a')==1:continue
  lin=linea_c(lv.get('c',''),lv.get('n',''))
  if norm(lv.get('c','')) not in casas_ok and lin=='DISENADOR':continue
  ps,ss,ms=calc(lv.get('k',0),lin,lv.get('c',''),lv.get('p_lafe',0))
  cmb.append({'id':'NEW_'+str(ix),'tipo':'NUEVO','n':lv.get('n',''),'c':lv.get('c',''),'l':lin,'i':lv.get('i',''),'k_nuevo':lv.get('k',0),'p_lafe':lv.get('p_lafe',0),'p_sug':ps,'s_sug':(math.ceil((kn+250)/5)*5 if 'arabe' in str(lin).lower() else math.ceil((kn*1.145)/5)*5),'m_sug':(math.ceil((kn+120)/5)*5 if 'arabe' in str(lin).lower() else math.ceil((kn*1.05)/5)*5)});ix+=1
 fecha_now=os.popen('date -u +%Y-%m-%dT%H:%M:%SZ').read().strip()
 if modo=='auto' and cmb:
     json.dump({'ids':[x['id'] for x in cmb]},open('aprobados.json','w',encoding='utf-8'),ensure_ascii=False)
     json.dump({'fecha':fecha_now,'cambios':cmb},open('pendientes.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
     sys.argv=[sys.argv[0],'aplicar']
     return main()
 json.dump({'fecha':fecha_now,'cambios':cmb},open('pendientes.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
if __name__=='__main__':main()
