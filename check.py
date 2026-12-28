import sys,time,json,csv,datetime as dt,urllib.request as U,urllib.parse
START='2026-12-28'; API='https://api.upstox.com/v'; CHK='10:15 11:15 12:15 13:15 14:15 15:15'.split(); SLOTS=['09:15']+CHK; HALF=[h[:3]+'45' for h in SLOTS]
HOL=set('2026-12-25 2027-01-26 2027-03-10 2027-03-22 2027-03-26 2027-04-14 2027-04-15 2027-04-19 2027-05-17 2027-06-16 2027-10-29'.split()); SHORT={'2026-11-08','2027-10-29'}
PAY,GET,HIT=1.01,.99,.98
UP=.01; BEST=.015; CALM=20; LOW=14; CAP=200000; LOCK=100000; RISK=.08; SIZE=.04
BOOK=BOOK2=(START,CAP,{})
IX={'NIFTY':('Nifty','NSE_INDEX|Nifty 50',100),'BANKNIFTY':('Bank Nifty','NSE_INDEX|Nifty Bank',500)}
PL={'og':('OG plan',['BANKNIFTY'],5,'time'),'quick':('BTST',list(IX),1,'next'),'ride':('Ride',list(IX),10,'max'),'pump':('Pump CE',list(IX),10,'max'),'pe':('Fall PE',list(IX),5,'time')}
DAYS={}; AT={}; MIN={}; VIX={}; CON={}; OPT={}; NOTE=[]; TODAY=PREV=''; LIM=BY=('9','')
note=lambda x:x in NOTE or NOTE.append(x)
now=lambda:dt.datetime.now(dt.timezone(dt.timedelta(minutes=330)))
D8=dt.date.fromisoformat
add=lambda d,n:str(D8(d)+dt.timedelta(n)); gap=lambda a,b:(D8(b)-D8(a)).days; opened=lambda d:D8(d).weekday()<5 and d not in HOL
day=lambda d:f"{D8(d):%a} {D8(d).day} {D8(d):%b}"; clock=lambda t:dt.datetime.strptime(t,'%H:%M').strftime('%I:%M %p').lstrip('0'); buyat=lambda h:h[:3]+'16'
def nxt(d,n=1):
    while n: d=add(d,1); n-=opened(d)
    return d
def web(u,n=4):
    for i in range(n):
        try: return U.urlopen(U.Request(u,headers={'User-Agent':'Mozilla/5.0','Accept':'*/*'}),timeout=25).read()
        except Exception as e: err=e; time.sleep(1+2*i)
    raise err
def candles(key,path):
    for u in '3/historical-candle/'+path.replace('30minute','minutes/30').replace('1minute','minutes/1').replace('/day/','/days/1/'),'2/historical-candle/'+path:
        try: r=json.loads(web(API+u.replace('KEY',urllib.parse.quote(key,safe='')),2 if u[0]=='3' else 4))['data']['candles']; break
        except Exception as e: err=e
    else: raise err
    if any(x[0][19:]!='+05:30' for x in r): raise ValueError('the times of the feed are not Indian time')
    return [(x[0][:10],x[0][11:16],*x[1:5]) for x in reversed(r)]
checks=lambda M,w=4:{h:c[2] for c in reversed(M) for h in CHK if h<=c[1]<=h[:3]+str(15+w)}
def live(s):
    M=MIN[s]=[c for c in candles(IX[s][1],'intraday/KEY/1minute') if c[0]==TODAY]; D=DAYS[s]
    if M:
        if D[-1][0]==TODAY: D.pop()
        D.append((TODAY,max(c[3] for c in M),M[-1][5])); H=AT[s][TODAY]=checks(M,0); miss=[h for h in CHK if h<M[-1][1] and h not in H]
        if miss: H.update({c[1]:c[2] for c in candles(IX[s][1],'intraday/KEY/30minute') if c[0]==TODAY and c[1] in miss})
        for h in miss:
            if h not in H and h[:2]==LIM[1][:2]: raise ValueError('the price of this check is missing')
            if h not in H: note(f'The {clock(h)} price of {IX[s][0]} is missing in the feed, so there was no check at that time.')
def yahoo(d):
    try: r=json.loads(web('https://query1.finance.yahoo.com/v8/finance/chart/%5EINDIAVIX?range=3mo&interval=1d',2))['chart']['result'][0]; return next(round(v,2) for t,v in zip(r['timestamp'],r['indicators']['quote'][0]['close']) if v and str(dt.date(1970,1,1)+dt.timedelta(seconds=t+19800))==d)
    except Exception: return
def load():
    NOTE.clear()
    for s,(_,key,_) in IX.items():
        D={c[0]:(c[0],c[3],c[5]) for c in candles(key,f'KEY/day/{TODAY}/{add(TODAY,-200)}') if c[0]<TODAY}; H=AT[s]={}; F={}
        for d,t,o,h,l,c in candles(key,f'KEY/30minute/{TODAY}/{add(TODAY,-80)}'):
            if d<TODAY: H.setdefault(d,{})[t]=o; F[d]=(d,max(h,F.get(d,(d,0))[1]),c)
        a=min(D); D.update({d:v for d,v in F.items() if d>a and d not in D})
        if PREV not in D: raise ValueError('no prices of '+PREV)
        for d in [x for x in sorted(D)[-42:] if x>=START and x not in SHORT and any(h not in H.get(x,{}) for h in CHK)]:
            M=candles(key,f'KEY/1minute/{d}/{d}'); H[d]=checks(M)
            if M and (M[0][1]>'10:15' or M[-1][1]<'15:15'): del D[d]
            elif len(H[d])<6: raise ValueError('check prices are missing on '+d)
        DAYS[s]=[D[d] for d in sorted(D) if d not in SHORT]; live(s)
    VIX.update({c[0]:c[5] for c in candles('NSE_INDEX|India VIX',f'KEY/day/{TODAY}/{add(TODAY,-100)}')})
    for d in [x[0] for x in DAYS['NIFTY'][-42:] if add(START,-9)<x[0]<TODAY and x[0] not in VIX]:
        M=candles('NSE_INDEX|India VIX',f'KEY/1minute/{d}/{d}'); v=M[-1][5] if M else yahoo(d)
        if not v and d==PREV: raise ValueError('no VIX of '+d)
        if not v: note(f'VIX of {day(d)} is missing everywhere, so the VIX of the day before is used for it.')
        VIX[d]=v or VIX[max(x for x in VIX if x<d)]
    for r in csv.DictReader(web('https://api.kite.trade/instruments/NFO').decode().splitlines()):
        if r['name'] in IX and r['instrument_type'] in('CE','PE'): CON.setdefault(r['name'],{}).setdefault(r['expiry'],{})[int(float(r['strike'])),r['instrument_type']]=(r['exchange_token'],int(r['lot_size']))
top=lambda D,i:max(x[1] for x in D[i-20:i])
vix=lambda D,i:VIX[D[i-1][0]]
avg=lambda D,i:sum(x[2] for x in D[i-50:i])/50
up=lambda D,i:D[i-1][2]*(1+UP)
down=lambda D,i:D[i-1][2]*(1-UP)
need=lambda D,i:max(up(D,i),avg(D,i))
room=lambda D,i:vix(D,i)<CALM and up(D,i)<avg(D,i)
ce=lambda D,i:up(D,i) if vix(D,i)<CALM else need(D,i)
late=lambda pl:pl in('og','pe')
rides=lambda pl:pl in('ride','pump')
def blocked(D,i):
    v=vix(D,i)
    return 'a close above its line in the last 10 days' if any(D[j][2]>top(D,j) for j in range(i-10,i)) else f'VIX was {v:.1f}, must be below {CALM}' if v>=CALM else ''
def signal(pl,s,i,p):
    D=DAYS[s]
    return p is not None and (p>top(D,i) and not blocked(D,i) if pl=='og' else p<down(D,i) and vix(D,i)<LOW if pl=='pe' else room(D,i) and up(D,i)<p<=avg(D,i) if pl=='pump' else p>need(D,i))
def month(d):
    n=int(d[:4])*12+int(d[5:7])
    while 1:
        x=str(dt.date(n//12,n%12+1,1)-dt.timedelta(1)); n+=1
        while D8(x).weekday()!=1: x=add(x,-1)
        while not opened(x): x=add(x,-1)
        if gap(d,x)>=15: return x
def pick(p,s,d,cp,two=0):
    x=month(d); E=sorted(CON.get(s,{}))
    if x>=TODAY:
        e=next((e for a,e in enumerate(E) if e[:7]==x[:7]<(E+[''])[a+1][:7]),'')
        if not e or abs(gap(e,x))>4 or len(CON[s][e])<60: raise ValueError('the contract list is not complete')
        x=e
    k=int(p*((1.015,.985),(1.02,.98))[two][cp=='PE']/IX[s][2]+.5)*IX[s][2]; tok,lot=CON.get(s,{}).get(x,{}).get((k,cp),('',0))
    return dict(exp=x,tok=tok,lot=lot,name=f'{s} {D8(x):%b} {k} {cp}'.upper())
def sellday(pl,s,sig,exp):
    D=DAYS[s]; i=[x[0] for x in D].index(sig)
    for j in range(i+1,len(D)):
        d=D[j][0]; q=AT[s].get(d,{}).get('15:15') if rides(pl) else None
        if q is not None and q<D[j-1][2]: return d,'weak'
        if j-i>=PL[pl][2] or rides(pl) and exp and gap(d,exp)<=3: return d,PL[pl][3]
def follow(t,c,end):
    c=[x for x in c if x[:2]<=LIM]; a=next((k for k,x in enumerate(c) if x[0]==t['sig'] and x[1]>=buyat(t['h'])),None)
    if a is None: return
    p=c[a][2]; t.update(raw=p,buy=p*PAY,stop=p/2,at=c[a][:2],now=c[-1][5],seen=c[-1][:2])
    for k in range(a,len(c)):
        d,m,o,_,l,_=c[k]
        if k>a and end and (d>end[0] or d==end[0] and m>='15:16'): t.update(got=o,out=o*GET,off=(d,m),why=end[1]); return
        if l<=t['stop'] and (d,m)<BY: x=min(o,t['stop']); t.update(got=x,out=max(.05,x*HIT),off=(d,m),why='stop'); return
def minutes(tok,a,b):
    if (tok,a,b) not in OPT:
        K='NSE_FO|'+tok; OPT[tok,a,b]=([c for c in candles(K,f'KEY/1minute/{b}/{a}') if c[0]<TODAY] if a<TODAY else [])+([c for c in candles(K,'intraday/KEY/1minute') if c[0]==TODAY] if b==TODAY else [])
    return OPT[tok,a,b]
counts=lambda pl:pl!='quick'
def run(pl,s,two=0):
    D=DAYS[s]; N=[x[0] for x in D]; L=[]; sold=''; k=next((i for i,d in enumerate(N) if d>=max(START,N[-26 if pl=='quick' else -40])),len(N))
    while k<len(N):
        d=N[k]; h=next((h for h in (CHK[-1:] if late(pl) else CHK[-1:]*(not two) if d==sold else CHK[:-1] if two else CHK) if signal(pl,s,k,AT[s].get(d,{}).get(h))),None)
        if h:
            t=dict(pl=pl,s=s,sig=d,h=h,up=AT[s][d][h]/D[k-1][2]-1,**pick(AT[s][d][h],s,d,'PE' if pl=='pe' else 'CE',two)); end=t['end']=sellday(pl,s,d,t['exp']); L.append(t)
            if not t['tok'] and t['exp']>=TODAY: k+=1; continue
            if t['tok']: follow(t,minutes(t['tok'],d,min(end[0],TODAY) if end else TODAY),end)
            sold=t['off'][0] if 'off' in t else end[0] if end and end[0]<TODAY else ''
            if not sold: break
            k=max(k,N.index(sold)-(pl!='og' and not(t.get('why')=='stop' and t['off'][1]>='15:16')))
        k+=1
    return L
def inr(v,plus=0):
    s=str(abs(round(v))); h,t=s[:-3],s[-3:]; g=[]
    while len(h)>2: g.insert(0,h[-2:]); h=h[:-2]
    return ('−' if round(v)<0 else '+' if plus and round(v) else '')+'₹'+','.join(([h] if h else [])+g+[t])
def gain(t,x): q=t['lot']*(t.get('n') or 1); b=t['buy']; f=40+.0003563*(b+x)*q; return (x-b)*q-(f*1.18+.00003*b*q+.0015*x*q)
net=lambda g,k:inr(sum(gain(t,t[k]) for t in ([t for t in g if t.get('n')] or g[:1])),1)
cost=lambda v:v+(20+.0003563*v)*1.18+.00003*v
def account(A,K=0,two=0):
    K=K or BOOK; T=sorted((t for t in A if counts(t['pl']) and t['exp']>K[0]),key=lambda t:(t.get('at',(t['sig'],buyat(t['h']))),t['pl']!='og',-abs(t['up']))); used=[]
    held=lambda t,x:'off' not in t or t['off']>x or t['off']==x and t['why']=='stop'; worth=lambda x:K[1]+sum(gain(t,t['out']) for t in used if not held(t,x)); cash=lambda x:worth(x)-sum(cost(t['buy']*t['lot']*t['n']) for t in used if held(t,x))
    for t in T:
        if 'buy' not in t: continue
        one=t['buy']*t['lot']; x=t['at']; room=cash(x)-LOCK*(not two); most=worth(x)*RISK; ride=rides(t['pl']); has=[u['pl'] for u in used if held(u,x)]; n=K[2].get((t['pl'],t['s'],t['sig']))
        no='' if n else 'another CE was open' if ride and any(map(rides,has)) else 'a CE was open' if t['pl']=='pe' and any(p!='pe' for p in has) else 'another PE was open' if t['pl']=='pe' and has else f'its stop could cost more than {inr(most)}' if one/2>most else 'free money is too low' if cost(one)>room else ''
        if no or n==0: t['no']=no or 'skipped before'
        else:
            if not n: n=max(1,int(min(room//one,(most if ride and t['up']>=BEST else worth(x)*SIZE*two)//(one/2)))); n-=cost(n*one)>room
            t['n']=n; used.append(t)
    return sum(gain(t,t.get('out',t['now'])) for t in used)+K[1],max(0,cash(('9',''))-LOCK),worth(('9',''))*RISK,[t for t in T if 'buy' not in t and t['exp']<TODAY]
def lots(g): n=sum(t.get('n',0) for t in g); return f"{n} lot{'s' if n>1 else ''}" if n else 'practice'
def group(L):
    G={}
    for t in L: G.setdefault((t['name'],t['at'],t.get('off')),[]).append(t)
    return sorted([(next((t for t in g if t.get('n')),g[0]),', '.join(PL[t['pl']][0] for t in g),g) for g in G.values()],key=lambda x:not x[0].get('n'))
def main(sl=False):
    global TODAY,PREV,LIM,BY
    T=now(); TODAY=str(T.date()); PREV=add(TODAY,-1)
    while not opened(PREV): PREV=add(PREV,-1)
    if opened(TODAY):
        try: HOL.update(x['date'] for x in json.loads(web(API+'2/market/holidays',2))['data'] if 'NFO' in x['closed_exchanges'])
        except Exception: pass
        while not opened(PREV): PREV=add(PREV,-1)
    if not opened(TODAY): return [],['**Market is closed today.**',f'Next check on {day(nxt(TODAY))} at 9:15 AM.']
    S=HALF if sl else SLOTS; slot=max([x for x in S if x<=f'{T+dt.timedelta(minutes=5):%H:%M}'],default=S[0]); full=46 if sl else 16; w=(T.replace(hour=int(slot[:2]),minute=46 if sl else 17,second=8,microsecond=0)-T).total_seconds()
    if w>560: return [],['**The first SL check is at 9:45 AM.**' if sl else '**The market opens at 9:15 AM.**']
    i=S.index(slot); at=lambda j,m:(TODAY,f'{SLOTS[j][:3]}{m}') if j>=0 else (PREV,f'15:{m}'); BY=at(i,full); LIM=BY if sl else at(i,18); SEE=min(at(i,46 if sl else 17),(TODAY,'15:44')); frm=at(i,16) if sl else at(i-1,46); since=at(i-1,18)
    time.sleep(max(w,0)); load()
    for n in range(16):
        if all(M and M[-1][1]>=min(SEE[1],'15:3') for M in MIN.values()) or n>7 and not any(MIN.values()): break
        time.sleep(15); [live(s) for s in IX]
    if not all(MIN.values()): return [],['**No live prices. The market looks closed today.**']
    for n in range(7):
        A=[t for pl in PL for s in PL[pl][1] for t in run(pl,s)]
        L=[t for t in A if t['tok'] and (t['sig']==TODAY and t['h']==slot or t['end'] and t['end'][0]==TODAY and slot=='15:15' or 'buy' in t and 'off' not in t) and t.get('seen',('',''))<SEE]
        if not L or n==6: break
        time.sleep(15); [OPT.pop(k) for k in list(OPT) if k[2]==TODAY]
    old=lambda t:t['seen'][0]<TODAY or int(SEE[1][:2])*60+int(SEE[1][3:])-int(t['seen'][1][:2])*60-int(t['seen'][1][3:])>15
    if any('buy' not in t or t['end'] and t['end'][0]==TODAY and slot=='15:15' and 'off' not in t or old(t) for t in L): raise ValueError('the option prices are late')
    B=[t for t in A if 'buy' in t]; P={s:MIN[s][-1][5] for s in IX}; push=[]; text=[]; value,free,most,lost=account(A)
    for t,w,g in group([t for t in B if t.get('why')=='stop' and t['off']>=frm]): push.append(f"Paper STOP {clock(t['off'][1])}, {lots(g)}: {t['name']} at {t['out']:,.2f} ({w}), {net(g,'out')}"); text+=[f"**Paper STOP hit: {t['name']}** ({w})",f"Sold at {t['out']:,.2f} (market {t['got']:,.2f} − 2%), {day(t['off'][0])} {clock(t['off'][1])}, bought at {t['buy']:,.2f}, {lots(g)}: {net(g,'out')}."]
    for t,w,g in () if sl else group([t for t in B if t.get('why','stop')!='stop' and t['off']>since]): push.append(f"Paper SELL, {lots(g)}: {t['name']} at {t['out']:,.2f} ({w}), {net(g,'out')}"); text+=[f"**Paper SELL: {t['name']}** ({w})",f"Sold at {t['out']:,.2f} (market {t['got']:,.2f} − 1%), {clock(t['off'][1])}, bought at {t['buy']:,.2f}, {lots(g)}: {net(g,'out')}."]
    ends=lambda t:'first day '+IX[t['s']][0]+' is below its last close at 3:15 PM' if rides(t['pl']) else day(nxt(t['sig'],PL[t['pl']][2]))+' at 3:15 PM'
    for t,w,g in () if sl else group([t for t in B if t['at']>since]): n=sum(x.get('n',0) for x in g) or 1; push.append(f"Paper BUY, {lots(g)}: {t['name']} at {t['buy']:,.2f} ({w}), stop {t['stop']:,.2f}"); text+=[f"**Paper BUY: {t['name']}** ({w})",f"Bought at {t['buy']:,.2f} (market {t['raw']:,.2f} + 1%), {clock(t['at'][1])}. {n} lot{'s' if n>1 else ''} = {t['lot']*n} qty = {inr(t['buy']*t['lot']*n)}. Stop {t['stop']:,.2f}.",'Why: '+(IX[t['s']][0]+' is above its highest price of 20 days.' if t['pl']=='og' else f"{IX[t['s']][0]} was {abs(t['up'])*100:.2f}% {'down' if t['up']<0 else 'up'} at {clock(t['h'])}.")]+[f"{PL[x['pl']][0]} sells: {ends(x)}." for x in g if 'off' not in x]+[f"Judge: takes it for the ₹2 lakh paper account, {lots(g)} ({', '.join(PL[x['pl']][0] for x in g if x.get('n'))}){', best setup' if any(x.get('n') and rides(x['pl']) and x['up']>=BEST for x in g) else ''}." if t.get('n') else next((f"Judge: does not take it, {x['no']}." for x in g if 'no' in x),'Judge: does not take it, BTST is practice only.')]
    for t in A:
        if not t['tok'] and t['sig']==TODAY and t['h']==slot: text.append(f"Signal: {t['name']} ({PL[t['pl']][0]}), but this strike is not in the contract list.")
    J=[t for t in B if t.get('n') and 'off' not in t]; one=any(rides(t['pl']) for t in J); bear=any(t['pl']=='pe' for t in J); D=DAYS['NIFTY']; v=vix(D,len(D)-1)
    early=[f"Stopped earlier{' today' if i else ', '+day(PREV)} ({w}): {t['name']}, {clock(t['off'][1])}, {net(g,'out')}." for t,w,g in group([t for t in B if t.get('why')=='stop' and ((TODAY,'') if i else (PREV,'15:16'))<=t['off']<frm])]
    O=[t for t in B if 'off' not in t]
    if sl: text=text or [f"**SL check {clock(slot)}: {'no SL hit' if O else 'no open trade'}.**"]
    m={s:round((P[s]/DAYS[s][-2][2]-1)*100,2) for s in IX}; text=text or [('**Market open. The judge is watching.** ' if slot=='09:15' else f'**Judge: no trade at {clock(slot)}.** ')+', '.join(f"{IX[s][0]} {'−' if x<0 else '+' if x else ''}{abs(x):.2f}%" for s,x in m.items())+' since the last close.']
    text+=early
    for t,w,g in group([t for t in O if sl or t['at']<=since]):
        weak=f" if {IX[t['s']][0]} is below {DAYS[t['s']][-2][2]:,.0f}"; text.append(f"Open ({w}, {lots(g)}): {t['name']}, {t['buy']:,.2f} to {t['now']:,.2f}, {net(g,'now')}, stop {t['stop']:,.2f}.")
        if not sl and slot<'15:15' and t['sig']<TODAY: text[-1]+=''.join(f" {PL[x['pl']][0]} sells today at 3:15 PM{'' if x['end'] else weak}." for x in g if x['end'] or rides(x['pl']))
    for s in IX if slot<'15:15' and not sl else ():
        D=DAYS[s]; k=len(D)-1; text.append(f'{IX[s][0]} {P[s]:,.0f}. CE above {ce(D,k):,.0f}'+(f', PE below {down(D,k):,.0f} at 3:15 PM' if v<LOW else '')+'.'+('' if s=='NIFTY' or blocked(D,k) and slot>'09:15' else f' OG plan cannot buy today: {blocked(D,k)}.' if blocked(D,k) else f' OG plan: CE above {top(D,k):,.0f} at 3:15 PM.'))
    if v>=LOW and slot=='09:15' and not sl: text.append(f'No PE today: VIX was {v:.1f}, must be below {LOW}.')
    if J and slot<'15:15' and not sl: text.append('Judge: '+('one CE is open, no second.' if one else 'a CE is still possible.')+(' No PE today.' if v>=LOW else ' One PE is open, no second.' if bear else ' A PE only if the CE is sold.'))
    text.append(f'₹2 lakh paper account (OG plan, one CE, one PE when no CE is open): {inr(value)}. {inr(LOCK)} is locked, {inr(free)} is free for trades. A normal stop may cost about {inr(most)}.'+(f' {len(lost)} older trades are missing in this number.' if lost else ''))
    if slot=='15:15' and not sl:
        try: Z=[t for pl in PL if counts(pl) for s in PL[pl][1] for t in run(pl,s,1)]; text.append('Judge 2, the new rule without a lock: '+inr(account(Z,BOOK2,1)[0])+'.'+''.join(f" Open: {lots([t])} {t['name']}, {t['buy']:,.2f} to {t['now']:,.2f}." for t in Z if t.get('n') and 'off' not in t))
        except Exception: pass
    text+=NOTE; then=clock(SLOTS[i+1]) if i<6 else f'{day(nxt(TODAY))}, 9:15 AM'
    return push,text+[f'Next check {then}.' if sl else f'Next SL check {clock(HALF[i])}, next full check {then}.']
def alerts(push):
    L=[]
    for x in push:
        if L and len(L[-1]+x)<188: L[-1]+=f' {x}.'
        else: L.append(x+('.' if x!='ERROR' else ''))
    return L or ['none']
if __name__=='__main__':
    a=sys.argv[1:]; time.sleep(sum(float(x) for x in a if x!='sl'))
    try: push,text=main('sl' in a)
    except Exception as e: push,text=['ERROR'],[f'{type(e).__name__}: {e}']
    for x in alerts(push): print('PUSH: '+x)
    print('\n'.join(text))
