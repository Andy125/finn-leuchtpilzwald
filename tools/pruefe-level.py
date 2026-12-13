# Prüft, ob in jedem Level das Mondtor erreichbar ist (ohne Gegner, Tore und Schalter gelten als öffenbar).
# Karten vorher im Browser holen: __finn.maps() als JSON nach /tmp/maps.json speichern.
import json,math
L=json.load(open('/tmp/maps.json'))
SOL=set('#BIJ<>')   # Kisten, Rätsel-, Zeittore und Brücken gelten als lösbar (die Rätsel selbst prüft der Browsertest)
def run(lv):
    g=lv['g'];H=len(g);W=len(g[0])
    t=lambda x,y:'#' if x<0 or x>=W else ('.' if y<0 or y>=H else g[y][x])
    free=lambda x,y:t(x,y) not in SOL and t(x,y)!='D' and not (t(x,y) in 'ru' and False)
    passable=lambda x,y:t(x,y) not in SOL           # Tore mit Schlüssel und Schalterblöcke gelten als offen
    deadly=lambda x,y:t(x,y) in '^L'
    G=lv['grav'];jv=lv['jv']
    def cols(px):
        d=jv*jv-2*G*px
        if d<0: return -1
        t2=(jv+math.sqrt(d))/G
        return int((1.9*t2+10)//16)
    rise=max(k for k in range(0,12) if cols(16*k)>=0)
    movers=set()
    for m in lv['m']:
        for f in (-1,-.5,0,.5,1):
            mx=m['x0']+f*m['dx'];my=m['y0']+f*m['dy']
            for k in range(int(m['w']//16)): movers.add((int(mx//16)+k,int(my//16)))
    def grd(x,y): c=t(x,y);return c in SOL or c in '=Cruzyv%' or (x,y) in movers or c=='D'
    def stand(x,y): return 0<=x<W and 0<=y<H and passable(x,y) and not deadly(x,y) and grd(x,y+1) and t(x,y)!='D'
    start=next((x,y) for y in range(H) for x in range(W) if g[y][x]=='P')
    exits={(x,y) for y in range(H) for x in range(W) if g[y][x]=='E'}
    pads={int(g[y][x]):(x,y) for y in range(H) for x in range(W) if g[y][x] in '123456'}
    seen=set();q=[('s',)+start];seen.add(q[0])
    def add(n):
        if n not in seen: seen.add(n);q.append(n)
    while q:
        n=q.pop()
        if n[0]=='s':
            _,x,y=n
            r=8 if t(x,y+1)=='J' else rise
            # Kiste als Stufe: links liegt eine Kiste, die man an eine Wand schieben kann
            if r==rise and any(g[yy][xx]=='%' for yy in range(H) for xx in range(0,x+1)) and (not passable(x+1,y) or not passable(x-1,y)): r=rise+1
            # Laufen
            for dx in (-1,1):
                if passable(x+dx,y) and not deadly(x+dx,y): add(('a',x+dx,y))
            # Springen
            for k in range(0,r+1):
                if not all(passable(x,y-j) for j in range(0,k+1)): break
                c=cols(16*k) if r==rise else 4
                for dx in range(-c,c+1): 
                    tx=x+dx
                    if all(passable(x+s,y-k) for s in range(0,dx+(1 if dx>=0 else -1),1 if dx>=0 else -1)): add(('a',tx,y-k))
            if (x,y) in pads.values():
                k=[k for k in pads if pads[k]==(x,y)][0];o=k+1 if k%2 else k-1
                if o in pads: add(('s',)+pads[o])
        else:
            _,x,y=n
            if not passable(x,y) or deadly(x,y): continue
            if stand(x,y): add(('s',x,y))
            # Schwimmen: im Wasser in alle Richtungen, an der Oberfläche heraus springen
            if t(x,y)=='w':
                for nx,ny in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                    if passable(nx,ny) and not deadly(nx,ny): add(('a',nx,ny))
                if t(x,y-1)!='w':
                    for k in (1,2,3):
                        for dx in (-2,-1,0,1,2):
                            if passable(x+dx,y-k): add(('a',x+dx,y-k))
            # Aufwind trägt nach oben
            if t(x,y)=='U' and passable(x,y-1): add(('a',x,y-1))
            # Gleiten: eine Reihe tiefer, bis zu 3 Spalten seitlich
            if y+1<H and not grd(x,y+1):
                for dx in (-2,-1,0,1,2):
                    if passable(x+dx,y+1) and all(passable(x+s,y) for s in range(0,dx+(1 if dx>=0 else -1),1 if dx>=0 else -1)): add(('a',x+dx,y+1))
            elif grd(x,y+1): add(('s',x,y))
    reached={(n[1],n[2]) for n in seen if n[0]=='s'}
    ok=bool(exits & reached)
    far=max(reached) if W>40 else min(reached,key=lambda s:s[1])
    return ok,far,exits
for i,lv in enumerate(L):
    ok,far,e=run(lv)
    print(f"{i+1:2} {lv['name']:<26} {'OK' if ok else 'NICHT ERREICHBAR'}  am weitesten: {far}  Ziel: {sorted(e)}")
