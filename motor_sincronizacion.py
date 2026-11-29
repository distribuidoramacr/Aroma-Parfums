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
def main():
 modo=sys.argv.pop(1) if len(sys.argv)>1 else 'escanear'
 a,d=open('datos.js',encoding='utf-8').read().split('=',1)
 items=json.loads(d.strip().rstrip(';'))
 if modo=='descartar':
  if not(os.path.exists('aprobados.json') and os.path.exists('pendientes.json')):return
  apr=json.load(open('aprobados.json',encoding='utf-8'))
  pend=json.load(open('pendientes.json',encoding='utf-8'))
  sids=set(str(x) for x in apr.get('ids',list()))
  pend.update({'cambios':list(c for c in pend.get('cambios',list()) if str(c.get('id','')) not in sids)})
  json.dump(pend,open('pendientes.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
  return
 if modo=='aplicar':
  if not(os.path.exists('aprobados.json') and os.path.exists('pendientes.json')):return
  apr=json.load(open('aprobados.json',encoding='utf-8'))
  pend=json.load(open('pendientes.json',encoding='utf-8'))
  sids,ped=set(str(x) for x in apr.get('ids',list())),apr.get('precios',dict())
  mp=dict((str(i.get('id','')),i) for i in items)
  mx=max((int(i.get('id',0)) for i in items if str(i.get('id','')).isdigit()),default=0)
  for c in pend.get('cambios',list()):
   cid=str(c.get('id',''))
   if cid not in sids:continue
   tp=c.get('tipo','')
   if tp=='NUEVO':
    mx+=1;pf=int(ped.get(cid,c.get('p_sug',0)));kf=int(c.get('k_nuevo',0))
    items.append({'id':mx,'n':c.get('n',''),'c':c.get('c',''),'l':c.get('l','DISENADOR'),'i':c.get('i',''),'k':kf,'p':pf,'s':m5a(kf+((pf-kf)*0.5)),'m':int(c.get('m_sug',0)),'a':0,'w':1,'o':0})
   elif cid in mp:
    it=mp.get(cid)
    if tp=='DISP':it.update({'a':int(c.get('a_nuevo',0))})
    elif tp in('SUBIO','BAJO','OFERTA'):
     kf=int(c.get('k_nuevo',it.get('k',0)));pf=int(ped.get(cid,c.get('p_sug',it.get('p',0))));sf=m5a(kf+((pf-kf)*0.5));mf=int(c.get('m_sug',it.get('m',0)))
     pa_v=int(c.get('p_ant',it.get('p',pf)));sv_v=pf-pa_v
     it.update({'k':kf,'p':pf,'s':sf,'m':mf,'sv':sv_v,'o':1 if sv_v<0 else 0,'w':0})
     if sv_v<0:it.update({'d':abs(sv_v),'ds':max(0,int(c.get('s_ant',sf))-sf),'dm':max(0,int(c.get('m_ant',mf))-mf),'df':abs(int(c.get('diff',0)))})
  open('datos.js','w',encoding='utf-8').write('window.PRODUCTOS='+json.dumps(items,ensure_ascii=False,separators=(',',':'))+';\n')
  pend.update({'cambios':list(c for c in pend.get('cambios',list()) if str(c.get('id','')) not in sids)})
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
  lv=vivo.get(cl);iid,ka,kn=str(it.get('id','')),int(it.get('k',0)),int(lv.get('k',0));lin=it.get('l',linea_c(it.get('c',''),it.get('n','')))
  if int(it.get('a',0))!=int(lv.get('a',0)):cmb.append({'id':iid,'tipo':'DISP','n':it.get('n',''),'c':it.get('c',''),'l':lin,'i':it.get('i',''),'a_nuevo':int(lv.get('a',0)),'detalle':'Agotado en La Fe' if lv.get('a')==1 else 'Disponible de nuevo'})
  if ka>0 and kn>0:
   df=kn-ka
   if abs(df)/float(ka)>0.40:continue
   if df>=20:
    ps,ss,ms=calc(kn,lin,it.get('c',''),lv.get('p_lafe',0))
    cmb.append({'id':iid,'tipo':'SUBIO','n':it.get('n',''),'c':it.get('c',''),'l':lin,'i':it.get('i',''),'k_ant':ka,'k_nuevo':kn,'diff':df,'p_ant':it.get('p',0),'p_sug':ps,'s_sug':ss,'m_sug':ms})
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
  cmb.append({'id':'NEW_'+str(ix),'tipo':'NUEVO','tr':0,'mv':0,'cl':0,'n':lv.get('n',''),'c':lv.get('c',''),'l':lin,'i':lv.get('i',''),'k_nuevo':lv.get('k',0),'p_lafe':lv.get('p_lafe',0),'p_sug':ps,'s_sug':ss,'m_sug':ms});ix+=1
 json.dump({'fecha':os.popen('date -u +%Y-%m-%dT%H:%M:%SZ').read().strip(),'cambios':cmb},open('pendientes.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
if __name__=='__main__':
    main()
    ejecutar_inteligencia_aroma()


# === INTELIGENCIA AUTOMATICA TENDENCIAS / TOP 10 / MAS VENDIDAS / CLASICAS / PROXIMAMENTE ===
def _norm_aroma(txt):
    t = str(txt or '').lower()
    for a, b in [('á','a'),('é','e'),('í','i'),('ó','o'),('ú','u'),('ñ','n'),('ò','o'),('à','a')]:
        t = t.replace(a, b)
    t = re.sub(r'\b(\d+\s*ml|edp|edt|parfum|extrait|intense|elixir|spray|tester|caja|set|for men|for women|homme|femme)\b', ' ', t)
    return re.sub(r'[^a-z0-9]+', ' ', t).strip()

def _calc_precios_motor(k, linea):
    k = int(round(float(k or 0)))
    es_arabe = 'arabe' in _norm_aroma(linea)
    p = math.ceil((k * 1.38 + 280) / 50.0) * 50 if es_arabe else math.ceil((k * 1.32 + 350) / 50.0) * 50
    s = math.ceil((k + (p - k) * 0.45) / 25.0) * 25
    m = math.ceil((k + (p - k) * 0.65) / 50.0) * 50
    if s <= k: s = k + 50
    if m < s: m = s + 50
    return k, int(p), int(s), int(m)

def _leer_best_selling_lafe():
    handles = []
    cols = ['perfumeria-para-el', 'perfumeria-para-ella', 'perfumeria-arabe']
    for col in cols:
        try:
            u = 'https://' + '://tiendalafe.com' + '/collections/' + col + '?sort_by=best-selling'
            req = Request(u, headers={'User-Agent': 'Mozilla/5.0'})
            html_col = urlopen(req, timeout=15).read().decode('utf-8', 'ignore')
            encontrados = re.findall(r'/products/([a-z0-9\-]+)', html_col)
            for h in encontrados:
                nh = _norm_aroma(h.replace('-', ' '))
                if nh and nh not in handles:
                    handles.append(nh)
        except Exception:
            pass
    return handles

def ejecutar_inteligencia_aroma(d_path='/content/datos.js'):
    raw = open(d_path, encoding='utf-8').read()
    _, _, body = raw.partition('=')
    items = json.loads(body.strip().rstrip(';'))
    cache_path = '/content/tendencias_cache.json'
    cache = {'prive': [], 'lafe_bs': []}
    if os.path.exists(cache_path):
        try:
            loaded = json.loads(open(cache_path, encoding='utf-8').read())
            if isinstance(loaded, dict):
                cache = loaded
            elif isinstance(loaded, list):
                cache['prive'] = loaded
        except Exception:
            pass

    try:
        u_prive = 'https://' + 'priveperfumes.com' + '/products.json?limit=250'
        req = Request(u_prive, headers={'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json'})
        pr_list = json.loads(urlopen(req, timeout=18).read().decode('utf-8')).get('products', [])
        if pr_list:
            cache['prive'] = pr_list
    except Exception:
        pass

    lafe_bs = _leer_best_selling_lafe()
    if lafe_bs:
        cache['lafe_bs'] = lafe_bs
    open(cache_path, 'w', encoding='utf-8').write(json.dumps(cache, ensure_ascii=False))

    prive_prods = cache.get('prive', [])
    lafe_bs_list = cache.get('lafe_bs', [])
    lafe_bs_rank = {h: i + 1 for i, h in enumerate(lafe_bs_list)}

    prive_map = {}
    for idx_p, pr in enumerate(prive_prods):
        nk = _norm_aroma(pr.get('title', ''))
        if nk and nk not in prive_map:
            imgs = pr.get('images') or []
            img_u = imgs[0].get('src', '') if (isinstance(imgs, list) and imgs and isinstance(imgs[0], dict)) else ''
            prive_map[nk] = {'rank': idx_p + 1, 'title': pr.get('title', ''), 'vendor': pr.get('vendor', ''), 'img': img_u}

    virales_kw = [
        'yara', 'khamrah', 'bharara king', 'hawas', '9pm', 'club de nuit', 'baccarat rouge',
        'stronger with you', 'born in roma', 'kayali', 'pistachio', 'le male', 'scandal',
        'good girl', 'libre', 'sauvage', 'eros', 'bad boy', 'my way', 'delina', 'layton',
        'aventus', 'al haramain', 'amber oud', 'asad', 'fakhar', 'bade al oud', 'eclaire',
        'bianco latte', 'liquid brun', 'vulcan', 'island', 'nitro', 'odyssey', 'turathi'
    ]
    super_ventas_hn = [
        'nautica voyage', 'yara', 'bharara king', 'hawas', 'club de nuit intense', '9pm',
        'khamrah', 'sauvage', 'good girl', '212', 'one million', 'invictus', 'eros',
        'acqua di gio', 'bleu de chanel', 'la vie est belle', 'light blue', 'libre',
        'born in roma', 'stronger with you', 'bad boy', 'scandal', 'le male', 'cloud',
        'thank u next', 'sweet like candy', 'amber oud', 'asad', 'fakhar', 'oud mood',
        'vip rose', 'bright crystal', 'versace pour homme', 'dylan blue', 'montblanc explorer',
        'legend', 'halloween', 'perry ellis 360', 'swiss army', 'starwalker', 'hugo man'
    ]
    clasicas_kw = [
        'drakkar noir', 'azzaro pour homme', 'lapidus', 'acqua di gio', 'dolce gabbana pour homme',
        'polo blue', 'polo sport', 'polo green', 'ralph lauren polo', 'tommy', 'fahrenheit',
        'cool water', 'eternity', 'obsession', '212', 'light blue', 'chanel no 5', 'jadore',
        'anais anais', 'leau dissey', 'issey miyake', 'one million', 'invictus', 'la vie est belle',
        'bleu de chanel', 'allure homme', 'terre dhermes', 'boss bottled', 'hugo man', 'ck one',
        'nautica voyage', 'aventus', 'green irish tweed', 'silver mountain water', 'club de nuit intense'
    ]

    existentes_norm = set()
    max_id = 0
    for it in items:
        max_id = max(max_id, int(it.get('id', 0)))
        existentes_norm.add(_norm_aroma(it.get('n', '')))
        k_act = int(it.get('k', 0) or 0)
        if it.get('a') == 1 and k_act > 0 and not it.get('k_fe') and not it.get('k_alt'):
            it['k_fe'] = k_act
        k_fe = int(it.get('k_fe', 0) or 0)
        k_alt = int(it.get('k_alt', 0) or 0)
        alt_disp = int(it.get('alt_disp', 0) or 0)
        if k_fe > 0 and alt_disp == 1 and k_alt > 0:
            k_win = min(k_fe, k_alt)
            it['k'], it['p'], it['s'], it['m'] = _calc_precios_motor(k_win, it.get('l', ''))
            it['a'] = 1
            it['prx'] = 0
        elif k_fe > 0:
            it['k'], it['p'], it['s'], it['m'] = _calc_precios_motor(k_fe, it.get('l', ''))
            it['a'] = 1
            it['prx'] = 0
        elif alt_disp == 1 and k_alt > 0:
            it['k'], it['p'], it['s'], it['m'] = _calc_precios_motor(k_alt, it.get('l', ''))
            it['a'] = 1
            it['prx'] = 0
        else:
            it['a'] = 0

    nuevos_prx = 0
    for nk, info in list(prive_map.items())[:80]:
        if nuevos_prx >= 12:
            break
        if 'pc ' not in nk and 'set ' not in nk and any(v in nk for v in virales_kw) and not any(nk in ex or ex in nk for ex in existentes_norm if len(ex) > 5):
            max_id += 1
            v_up = str(info['vendor'] or 'DISENADOR').upper()
            lin = 'ARABE' if any(x in v_up for x in ['LATTAFA','ARMAF','AFNAN','RASASI','BHARARA','AL HARAMAIN','PARIS CORNER','FRENCH AVENUE']) else 'DISENADOR'
            items.insert(0, {
                'id': max_id, 'n': info['title'], 'c': v_up, 'l': lin, 'i': info['img'],
                'k': 0, 'p': 0, 's': 0, 'm': 0, 'a': 0, 'w': 1, 'o': 0,
                't10': 0, 'tr': 1, 'mv': 0, 'cl': 0, 'prx': 1, 'k_fe': 0, 'k_alt': 0, 'alt_disp': 0
            })
            existentes_norm.add(nk)
            nuevos_prx += 1

    candidatos_t10 = []
    candidatos_mv = []
    for it in items:
        it['t10'] = 0
        it['tr'] = 1 if it.get('prx') == 1 else 0
        it['mv'] = 0
        it['cl'] = 0
        nk = _norm_aroma(it.get('n', ''))
        disp = (it.get('a') == 1)
        score = 0
        mv_score = 0
        if nk in lafe_bs_rank:
            rk_lf = lafe_bs_rank[nk]
            score += max(20, 140 - rk_lf)
            mv_score += max(30, 150 - rk_lf)
        if nk in prive_map:
            rk_pr = prive_map[nk]['rank']
            score += max(10, 110 - rk_pr)
            mv_score += max(15, 100 - rk_pr)
        if any(sv in nk for sv in super_ventas_hn):
            mv_score += 55
        if any(v in nk for v in virales_kw):
            score += 65
            if disp or it.get('prx') == 1:
                it['tr'] = 1
        if disp and it.get('w') == 1:
            score += 25
            it['tr'] = 1
        if disp and it.get('o') == 1:
            score += 20
            mv_score += 25
        if disp and any(c in nk for c in clasicas_kw):
            it['cl'] = 1
        if disp and score > 0:
            candidatos_t10.append((score, int(it.get('id', 0)), it))
        if disp and mv_score > 0:
            candidatos_mv.append((mv_score, int(it.get('id', 0)), it))

    candidatos_t10.sort(key=lambda x: (x[0], x[1]), reverse=True)
    for _, _, it in candidatos_t10[:10]:
        it['t10'] = 1

    candidatos_mv.sort(key=lambda x: (x[0], x[1]), reverse=True)
    for _, _, it in candidatos_mv[:85]:
        it['mv'] = 1

    out = 'window.PRODUCTOS=' + json.dumps(items, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(d_path, 'w', encoding='utf-8').write(out)
    return len(items), sum(1 for x in items if x.get('t10') == 1), sum(1 for x in items if x.get('tr') == 1), sum(1 for x in items if x.get('mv') == 1), sum(1 for x in items if x.get('cl') == 1), sum(1 for x in items if x.get('prx') == 1)
