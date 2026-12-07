import json,collections,sys
# 内側21マス×上半分9行(+中央1行)。下半分は上下ミラー(a<->b)。外周は#
M={}
M['desert']=dict(n='砂塵の遺跡',st='desert',top=[
"a.a....S....S....a.a.",
".a....R..P....R.....a",
"....S....SS...S..P...",
"..P...B.......B......",
"...R...##..##...R....",
"S.....#.......#....S.",
"....B....P..P....B...",
"..SS.....B..B.....SS.",
"P....R...S..S...R...P"],mid="...S..V........V..S..")
M['dock']=dict(n='港のコンテナヤード',st='dock',top=[
"a.a...CC....DD...a.a.",
".a....CC....DD....a..",
".........P..P........",
"EE..W......W.....CC..",
"EE..W..CC..W.....CC..",
"....W..CC..W.........",
"...DD........EE...B..",
"B..DD..P..P..EE...B..",
"....W.......W........"],mid="CC....B..W.W..B....DD")
M['snow']=dict(n='雪原の山荘',st='snow',top=[
"a.a.....##....##.a.a.",
".a..N...##....##..a..",
"......R........R.....",
"..B..##........##..B.",
"...N.#..S....S..#.N..",
"..R..#..........#..R.",
"...........BB........",
".N...Y.....BB.....Y..",
"..S....##....##...S.."],mid="....R..N......N..R...")
M['factory']=dict(n='廃工場',st='factory',top=[
"a.a......PP......a.a.",
".a..##..........##.a.",
"....##...B..B...##...",
".P......B....B......P",
"..W...##........##...",
"..W...##...BB...##.W.",
"B....P........P....B.",
"..CC..W......W..CC...",
"..CC.............CC.."],mid="..B.....P....P.....B.")
M['forest']=dict(n='霧の森キャンプ',st='forest',top=[
"a.a..N....Y.....N.a.a",
".a.....Y...N......a..",
"N...R.........R.....N",
"..Y.....B..B....Y....",
"....N......S.....N...",
".R.....YY......RR....",
"...B....N..N....B....",
"N...S..........S...N.",
"...Y....R....R.Y....."],mid="..N..B...Y..Y...B..N.")
M['night']=dict(n='ネオン裏路地',st='night',top=[
"a.a....P....P....a.a.",
".a..B..........B..a..",
"..##..V.....V...##...",
"..##..........#......",
"......W.B..B.W....##.",
"B..P.........P....##.",
"...W..##....##..W....",
"V.....##..B.##.....V.",
"..B..P...W..W..P..B.."],mid="....W..V......V..W...")
def fix(r):
    return r
res={}
bad=0
for k,m in M.items():
    top=m['top'];mid=m['mid']
    for i,r in enumerate(top+[mid]):
        if len(r)!=21: print(k,'row',i+1,len(r),r);bad+=1
    inner=top+[mid]+[r.replace('a','x').replace('b','a').replace('x','b') for r in top[::-1]] if False else None
    res[k]=m
if bad: sys.exit(1)
def build(m):
    top=m['top'];mid=m['mid']
    def sw(r):return ''.join({'a':'b','b':'a'}.get(c,c) for c in r)
    rows=['#'*23]+['#'+r+'#' for r in top]+['#'+mid+'#']+['#'+sw(r)+'#' for r in top[::-1]]+['#'*23]
    return rows
def check(rows,name):
    H=len(rows);W=len(rows[0]);assert all(len(r)==W for r in rows),name
    wall=set('#PBCDEWSRYNV')
    free=[(c,r) for r in range(H) for c in range(W) if rows[r][c] not in wall]
    s=free[0];seen={s};q=collections.deque([s])
    while q:
        c,r=q.popleft()
        for dc,dr in((1,0),(-1,0),(0,1),(0,-1)):
            n=(c+dc,r+dr)
            if n in free_set and n not in seen:seen.add(n);q.append(n)
    return len(free),len(seen)
out=[]
for k,m in res.items():
    rows=build(m)
    global free_set
    free_set=set((c,r) for r in range(len(rows)) for c in range(len(rows[0])) if rows[r][c] not in set('#PBCDEWSRYNV'))
    f,s=check(rows,k);na=sum(r.count('a') for r in rows);nb=sum(r.count('b') for r in rows)
    print(k,len(rows),len(rows[0]),'free',f,'reach',s,'a',na,'b',nb)
    out.append(dict(n=m['n'],st=m['st'],g=rows))
json.dump(out,open('newmaps.json','w'),ensure_ascii=False)
