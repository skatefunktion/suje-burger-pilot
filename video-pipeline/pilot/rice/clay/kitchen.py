from farm import *


def dryer_ribs(pos,g):
    for i in range(10):
        ring=roundtube((pos[0],pos[1],pos[2]+i*.081),.711,.019,"sage",g)

def dryer_room(g, sign=False):
    box((0,-.70,.115),(11,7.8,.22),"tile",g,r=.09)
    box((0,2.07,2.20),(11,.23,4.40),"cream",g,r=.07)
    for i in range(18):
        box(((i-8.5)*.49,1.94,1.80),(.025,.028,3.49),"sand",g,r=.008)
    box((0,1.94,.47),(10.9,.06,.41),"sage",g,r=.038)
    for x in (-3.1,2.18):
        box((x,1.79,1.87),(1.18,.21,1.11),"slate",g,r=.039)
        box((x,1.67,1.87),(1.04,.046,.98),"window",g,r=.025)
        for y in (-.25,.23):
            box((x+y,1.64,1.87),(.043,.015,.98),"ivory",g,r=.007)
        box((x,1.64,1.92),(1.04,.023,.045),"ivory",g,r=.007)
    if sign:
        box((-.57,1.80,2.09),(1.47,.085,.52),"ivory",g,r=.035)
        label3d("정미소",(-.57,1.74,2.09),.31,"brown",g)

def dry(fps):
    g=grp()
    c=cam((1.45,-9.31,5.5),(0,0,1.98),5.68)
    dryer_room(g,sign=True)
    for x,y in ((.65,.48),(1.57,.48),(.65,1.15),(1.57,1.15)):
        box((x,y,.41),(.11,.10,.44),"slate",g)
    profile=[(.01,0),(.47,.0),(.62,.13),(.70,.30),(.71,.39),(.71,1.43),(.69,1.57),(.58,1.76),(.26,1.82),(.001,1.82)]
    lathe((1.11,.83,.48),profile,"sage",g,n=48)
    dryer_ribs((1.11,.83,.91),g)
    box((1.04,.09,1.18),(.50,.31,.44),"deep",g,r=.09)
    box((1.04,-.09,1.23),(.334,.077,.213),"water",g,r=.065)
    for i in range(3):
        ell((.93+.110*i,-.139,1.152),(.035,.023,.034),["gold","leaf","straw"][i],g)
    pipe([(1.36,.77,2.17),(2.08,.73,2.17),(2.25,.68,1.99),(2.27,.53,1.44)],.09,"slate",g,False)
    for i in range(8):
        box((1.69,.34,.49+.205*i),(.30,.045,.039),"steel",g,r=.016)
    for x in (1.55,1.84):
        pipe([(x,.365,.42),(x,.365,2.14),(x,.52,2.24)],.030,"slate",g,False)
    for x in (-2.76,-2.32):
        sack((x,1.19,.233),g,.72,x*.13)
    pipe([(1.11,.72,.52),(.79,.19,.48),(.34,-.05,.81),(-.10,-.23,1.04)],.14,"steel",g,False)
    box((-.15,-.31,.70),(.64,.71,.69),"oliveblue",g,r=.14)
    box((-.15,-.31,1.02),(.52,.57,.083),"heel",g)
    vehicle,wheels=truck((-1.62,-.31,.26),g,"husk","teal",math.pi)
    vehicle.scale=(.72,)*3
    key(vehicle,1,loc=(-1.01,-.31,.26))
    key(vehicle,fps+1,loc=(-1.62,-.31,.26))
    for w in wheels:
        key(w,1,rot=(0,0,0)); key(w,fps+1,rot=(0,2.7,0))
    person((-1.90,.67,.23),g,shirt="slate",hat=None,scale=.94,angle=.1,
           arm_r=((.28,-.14,1.19),(.38,-.36,1.08)))
    fall_grain((-.50,-.29,1.078),(-.16,-.31,1.02),["husk","straw","sand"],g,fps,1.11,3.08,.051,40)
    for i in range(3):
        h=grp((.95,-.22,1.39+.11*i),g)
        pipe([(0,0,0),(.18,0,.061),(.41,0,0),(.56,0,.057)],.014,"ripple",h)
        for k in range(1,5*fps,3):
            x=.90+((k+i*2)%9)*.035
            key(h,k,loc=(x,-.22,1.39+.11*i),linear=True)
        visible(h,round(fps*2.10)+1)
    angle(c,fps,5,(.06,.22,-.02))

def mill(fps):
    g=grp()
    c=cam((.22,-8.85,5.97),(0,0,1.32),6.16)
    dryer_room(g)
    box((0,-.82,.151),(8.2,2.01,.163),"lightwood",g,r=.06)
    for y in (-1.79,-1.72):
        box((0,y,.24),(8.04,.026,.014),"wood",g,r=.006)
    body=grp((0,.89,.16),g)
    box((0,0,.50),(2.11,.96,1.0),"teal",body,r=.16)
    box((0,-.50,.63),(1.24,.063,.53),"sage",body,r=.062)
    box((0,-.54,.73),(.75,.035,.13),"deep",body,r=.018)
    for i in range(3):
        ell((i*.12-.12,-.546,.569),(.033,.021,.032),["straw","leaf","cream"][i],body)
    box((-.62,0,1.06),(.75,.70,.13),"steel",body)
    box((-.62,0,1.22),(.59,.56,.27),"sage",body,r=.086)
    box((-.62,0,1.365),(.49,.45,.048),"heel",body)
    heap((-.62,0,1.36),"husk",body,.24,23,.039)
    pipe([(.78,-.065,.64),(1.20,-.07,.640),(1.31,-.12,.35)],.083,"slate",body,False)
    for x in (.57,.68,.79,.90):
        box((x,-.504,.38),(.043,.037,.31),"deep",body,r=.016)
    for x in (-1.05,1.15):
        box((x,0,.111),(.22,.85,.17),"slate",body,r=.047)
    sack((2.60,.86,.23),g,.89,-.10)
    sack((2.27,1.03,.23),g,.72,.13)
    for i,(x,k) in enumerate(zip((-2.05,0,2.05),("husk","bran","rice"))):
        q=grp((x,-.67,.23),g)
        box((0,0,.065),(1.73,1.26,.13),"sage" if i==1 else "cream",q,r=.085)
        box((0,0,.133),(1.55,1.09,.026),"lightwood",q,r=.013)
        o=heap((0,0,.172),k,q,.81,118,.089)
        key(q,1,loc=(x,-.63,.225))
        key(q,1+round((.42+i*1.35)*fps),loc=(x,-.63,.225))
        key(q,1+round((.91+i*1.35)*fps),loc=(x,-.78,.225))
        if i:
            visible(o,max(2,1+round((1.2+(i-1)*1.55)*fps)))
    for i in range(2):
        x=-1.02+i*2.04
        pipe([(x-.13,-1.12,.282),(x+.13,-1.12,.282)],.022,"deep",g,False)
        pipe([(x+.03,-1.257,.282),(x+.17,-1.12,.282),(x+.03,-.986,.282)],.022,"deep",g,False)
    fall_grain((1.31,.77,.51),(2.06,-.34,.39),["rice","cream"],g,fps,3.01,4.87,.046,21)
    package=grp()
    dryer_room(package)
    box((0,0,.122),(7.9,2.8,.238),"lightwood",package,r=.052)
    box((-1.45,1.29,1.72),(.64,.50,1.30),"sage",package,r=.06)
    pipe([(-1.45,.98,1.91),(-1.45,.53,1.85),(-1.45,.18,1.55)],.16,"slate",package,False)
    cloth=[(.001,0),(.49,0),(.62,.16),(.65,.62),(.58,.99),(.51,1.08),(.43,1.08),(.47,.96),(.52,.34),(.001,.27)]
    lathe((-1.44,.04,.23),cloth,"cream",package)
    box((-1.44,-.602,.82),(.61,.06,.32),"sage",package,r=.055)
    label3d("쌀",(-1.44,-.639,.82),.24,"brown",package)
    heap((-1.44,.04,1.08),"rice",package,.54,63,.064)
    sack((.20,.12,.26),package,1.44,-.06)
    sack((1.18,.49,.25),package,1.32,.11)
    fall_grain((-1.45,.17,1.58),(-1.44,.04,1.12),["rice","ivory"],package,fps,5.04,6.71,.048,40)
    cut=1+round(fps*5.15)
    insert=cam((.86,-7.65,4.47),(-.35,0,1.61),4.41)
    scene.timeline_markers.new("Milling table",frame=1).camera=c
    scene.timeline_markers.new("Bagging",frame=cut).camera=insert
    g.location=(0,0,0); key(g,cut-1,loc=(0,0,0)); key(g,cut,loc=(0,0,-40))
    package.location=(0,0,0); key(package,cut-1,loc=(0,0,-40)); key(package,cut,loc=(0,0,0))
    angle(c,fps,7,(0,.15,-.08))

def storefront(g):
    box((0,0,.118),(15,8,.237),"sand",g,r=.06)
    box((0,-1.55,.253),(14.84,2.58,.061),"night",g)
    box((0,-.321,.265),(14.7,.11,.074),"steel",g)
    for i in range(31):
        box(((i-15)*.37,-.245,.275),(.019,.19,.023),"lightwood",g,r=.007)
    for i in range(7):
        box((-.175+i*.55,-1.10,.290),(.248,.051,.019),"cream",g,r=.009)
    box((.23,.58,.305),(5.63,1.92,.138),"lightwood",g)
    for x,y,w,h,col in ((-3.14,1.60,2.22,2.32,"tile"),(3.53,1.76,2.53,2.19,"sand"),(.28,2.38,4.15,2.33,"ivory")):
        box((x,y,.25+h*.5),(w,1.32,h),col,g,r=.048)
        box((x,y,.27+h),(w*1.04,1.39,.096),"slate",g,r=.027)
        for offs in (-.44,.44):
            for f in (1.09,1.86):
                box((x+offs,y-.67,f),(.45,.053,.51),"ivory",g,r=.025)
                box((x+offs,y-.71,f),(.37,.038,.42),"shadowglas",g,r=.014)
                box((x+offs,y-.738,f),(.032,.022,.41),"steel",g,r=.012)
        for f in (.65,1.42,2.20):
            box((x,y-.67,f),(w,.048,.038),"lightwood",g,r=.011)
    box((.34,.88,1.145),(4.14,1.52,1.76),"cream",g,r=.08)
    box((.34,.88,2.02),(4.23,1.54,.13),"sage",g)
    box((.35,.077,.939),(3.81,.141,.98),"oliveblue",g,r=.071)
    box((.97,-.010,.903),(1.72,.073,.724),"shadowglas",g)
    box((.97,-.052,.903),(1.58,.057,.622),"window",g)
    box((.90,-.088,.903),(.053,.033,.627),"steel",g)
    box((.98,-.103,.744),(1.57,.023,.041),"steel",g)
    for j in range(5):
        x=.41+j*.27
        box((x,-.075,.663),(.14,.031,.13),"sand" if j%2 else "cream",g,r=.016)
    for i in range(5):
        box((-1.645,.051,.46+i*.223),(.193,.037,.017),"sand",g,r=.008)
    box((-.95,-.019,.808),(.66,.11,1.051),"teal",g,r=.065)
    box((-.95,-.085,.938),(.479,.026,.63),"window",g,r=.041)
    box((-.69,-.105,.76),(.044,.035,.175),"cream",g)
    box((.34,-.022,1.80),(2.67,.17,.261),"cream",g,r=.051)
    label3d("동네 쌀가게",(.34,-.119,1.803),.27,"brown",g)
    for i in range(13):
        o=box((-1.56+i*.29,-.249,1.60),(.279,.56,.081),"rust" if i%2==0 else "ivory",g,r=.027)
        o.rotation_euler.x=.214
        box((-1.56+i*.29,-.504,1.541),(.275,.078,.115),"rust" if i%2==0 else "ivory",g,r=.033)
    sack((1.58,-.14,.372),g,.63,-.107)
    sack((1.94,-.12,.376),g,.67,.13)
    sack((1.80,-.16,.616),g,.61,-.27)
    for x in (-2.31,2.72):
        lathe((x,.07,.30),[(.01,0),(.19,0),(.24,.26),(.22,.28),(.18,.25),(.01,.04)],"ivory",g,n=22)
    tree((-2.55,.29,.349),g,.85)
    tree((2.83,.35,.35),g,.69)

def room(g,table=True):
    box((0,.12,.108),(10,7.58,.218),"sage",g,r=.09)
    box((0,1.49,1.85),(10,.182,3.35),"cream",g,r=.065)
    for i in range(16):
        for j in range(3):
            box(((i-7.5)*.488+(j%2)*.17,1.389,.998+j*.285),(.467,.033,.273),"ivory",g,r=.023)
    box((1.20,1.20,1.88),(2.72,.45,.073),"lightwood",g)
    box((-1.64,1.355,1.54),(1.45,.124,.698),"sage",g,r=.06)
    box((-1.64,1.271,1.54),(1.25,.052,.54),"window",g,r=.04)
    for x in (-1.96,-1.38):
        hill((x,1.238,1.36),g,"oliveblue",.316,.175).scale.y=.029
    box((-1.64,1.231,1.54),(.053,.034,.52),"cream",g)
    box((-1.64,1.231,1.53),(1.25,.033,.047),"cream",g)
    for i in range(2):
        roundtube((1.16+i*.34,1.24,1.995),.134,.22,"sand" if i==0 else "sage",g)
    tea=grp((1.94,1.22,1.91),g)
    box((0,0,.18),(.31,.23,.33),"cream",tea)
    shoot((0,0,.32),tea,.33,5)
    if table:
        box((0,.20,.50),(7.79,1.76,.69),"sage",g,r=.075)
        for i in range(13):
            box(((i-6)*.548,-.704,.52),(.49,.092,.486),"oliveblue",g,r=.046)
            box(((i-6)*.548,-.764,.595),(.17,.055,.047),"steel",g)
        box((0,.19,.883),(8,1.92,.105),"lightwood",g,r=.043)
    return g

def deliver(fps):
    c=cam((.61,-9.3,4.44),(0,0,1.75),5.35)
    road=paddy("harvest")
    box((0,-1.58,.61),(15,.83,.10),"night",road,r=.032)
    for x in (-2.73,-1.87,-1.01,-.15,.71,1.57,2.43):
        box((x,-1.65,.672),(.35,.034,.014),"cream",road,r=.006)
    for j in range(3):
        for i in range(8):
            shoot((-2.66+i*.62,-.70+j*.58,.56),road,.14,i+j)
    paddy_rows(road,-5,5,.69,3.20,.54,.21,.52,True)
    carrier,tires=truck((-.69,-1.60,.66),road,"bags","teal")
    carrier.scale=(.73,)*3
    street_start=1+round(fps*.92)
    parked=round(fps*2.24)
    cut=round(fps*3.41)+1
    key(carrier,1,loc=(-1.41,-1.60,.66)); key(carrier,street_start,loc=(2.26,-1.60,.66),linear=True)
    for q in tires:
        key(q,1,rot=(0,0,0)); key(q,street_start,rot=(0,14.6,0),linear=True)
    visible(road,1,street_start)
    street=grp()
    storefront(street)
    v,w=truck((-2.42,-.92,.284),street,"bags","teal")
    v.scale=(.69,)*3
    key(v,street_start,loc=(-2.96,-.92,.287)); key(v,parked,loc=(.19,-.92,.287))
    for q in w:
        key(q,street_start,rot=(0,0,0)); key(q,parked,rot=(0,12.7,0))
    visible(street,street_start,cut)
    customer=person((-1.36,-.67,.290),street,shirt="cloth",pants="night",hat=None,angle=-.24,scale=.66,
                    arm_l=((- .26,-.18,1.14),(- .17,-.35,1.04)),
                    arm_r=((.32,-.18,1.18),(.17,-.35,1.04)))
    key(customer,round(fps*2.53),loc=(-1.36,-.67,.290))
    key(customer,round(fps*3.31),loc=(-1.67,-.62,.290),rot=(0,0,-.43))
    sack((0,-.475,.757),customer,.84)
    visible(customer,parked,cut)
    interior=room(grp())
    b=grp((.26,-.24,1.02),interior); sack((0,0,0),b,1.18,-.08)
    sleeve=hand((.23,-.22,.86),b,rot=(.4,0,-1.38),sleeve="cloth")
    visible(interior,cut)
    key(b,cut,loc=(.26,-.24,1.36)); key(b,cut+4,loc=(.26,-.24,.949))
    visible(sleeve,cut,cut+7)
    close=cam((.56,-7.9,5.77),(.24,0,1.38),3.29)
    scene.timeline_markers.new("Street",frame=1).camera=c
    scene.timeline_markers.new("Kitchen",frame=cut).camera=close
    angle(c,fps,5,(.03,.13,-.03))

def water_pour(g,start,stop,fps):
    for j in range(12):
        q=ell((-1.79,-.024,1.68),(.020,.026,.075),"water",g,detail=8)
        a=round(fps*start)+j+1
        end=round(fps*stop)+1
        visible(q,a,end) if a<end else visible(q,end+1)
        for f in range(a,end):
            u=((f-a)%5)/5
            key(q,f,loc=(-1.79,-.024 + .014*(j%2),1.69-.55*u),linear=True)

def cook(fps):
    c=cam((.98,-7.85,5.25),(-.25,0,1.72),4.80)
    g=room(grp())
    box((-1.80,-.06,.943),(1.14,.94,.072),"slate",g,r=.065)
    wash=bowl((-1.80,-.08,.972),g,.40,False,True)
    ell((-1.80,-.08,1.20),(.413,.411,.031),"water",g)
    for i in range(28):
        a=TAU*rng.random(); rr=.314*math.sqrt(rng.random())
        grain((-1.8+rr*math.sin(a),-.08+rr*math.cos(a),1.223),"ivory",g,rng.uniform(.038,.062),a)
    pipe([(-1.80,.37,1.0),(-1.80,.37,1.61),(-1.80,.27,1.75),(-1.80,.02,1.75),(-1.80,-.025,1.66)],.039,"steel",g)
    box((-1.80,.40,.952),(.32,.21,.081),"slate",g,r=.024)
    box((-1.52,.34,1.033),(.038,.173,.044),"steel",g,r=.016)
    box((.18,-.54,.946),(1.05,.66,.054),"paper",g,r=.019)
    water_pour(g,.03,1.93,fps)
    rinse=hand((-1.75,-.067,1.23),g,rot=(.11,0,-.72),sleeve="sage")
    for i in range(9):
        a=i*TAU/5
        key(rinse,1+i,loc=(-1.75+.088*math.sin(a),-.061+.067*math.cos(a),1.23),rot=(.11,0,-.72+.15*math.sin(a)),linear=True)
    visible(rinse,1,round(fps*1.7)+2)
    pos=(.94,-.22,.94)
    cooker,lid=cooking_pot(pos,g,False)
    final,newlid=cooking_pot(pos,g,True)
    tclose=round(fps*2.64)+1
    topen=round(fps*3.92)+1
    jug=grp((1.67,-.30,1.91),g)
    lathe((0,0,0),[(.01,0),(.19,0),(.24,.05),(.25,.39),(.21,.46),(.17,.46),(.18,.36),(.17,.12),(.001,.10)],"sage",jug)
    pipe([(.21,0,.34),(.39,0,.32),(.40,0,.16),(.21,0,.11)],.043,"sage",jug)
    hand((.29,-.04,.19),jug,size=.70,rot=(.4,0,-1.65),sleeve="sage")
    tip=round(fps*1.48)+1
    clear=round(fps*2.32)+1
    key(jug,tip,loc=(1.68,-.14,1.94),rot=(0,0,0))
    key(jug,tip+2,loc=(1.32,-.24,1.93),rot=(0,-1.05,0))
    key(jug,clear-1,loc=(1.55,-.24,2.02),rot=(0,-.41,0))
    visible(jug,tip,clear)
    fall_grain((1.00,-.22,2.10),(.95,-.22,1.69),["ripple","water"],g,fps,1.72,1.91,.045,12)
    key(lid,1,rot=(-1.22,0,0)); key(lid,round(fps*1.64),rot=(-1.22,0,0)); key(lid,tclose,rot=(0,0,0))
    visible(cooker,1,topen)
    visible(final,topen)
    key(newlid,topen,rot=(0,0,0)); key(newlid,topen+4,rot=(-1.29,0,0))
    k=steam((.90,-.24,1.67),fps,g,strength=1.5); visible(k,topen+3)
    ladle=grp((.87,-.47,1.68),g)
    paddle=spoon((0,0,0),ladle,scale=.87,food=True)
    held=hand((.09,.54,.016),ladle,size=.95,rot=(0,0,.10),sleeve="sage")
    delay=round(fps*4.74)
    key(ladle,delay,loc=(.90,-.41,1.58),rot=(0,0,-.64))
    key(ladle,6*fps,loc=(.56,-.64,2.01),rot=(.1,0,-.51))
    visible(ladle,delay)
    angle(c,fps,6,(.04,.18,-.04))

def arm_motion(actor,fps):
    shoulder=Vector((.262,-.004,.973))
    arm_upper=ell(shoulder,(.092,.091,.14),"cloth",actor)
    ea=ell((.3,-.16,.78),(.088,.086,.092),"cloth",actor)
    arm_lower=ell((.3,-.28,.78),(.082,.083,.14),"cloth",actor)
    palm=ell((.31,-.38,.78),(.072,.061,.080),"skin",actor,detail=10)
    utensil=spoon((.3,-.7,.8),actor,.49)
    serving=heap((0,0,.065),"rice",utensil,.19,16,.033)
    visible(serving,round(fps*1.86)+1,round(fps*3.48)+1)
    for f in range(1,5*fps+1):
        t=(f-1)/fps
        if t<1.85:
            r=min(1,t/1.78); r=r*r*(3-2*r)
            wrist=Vector((.30-.004*r,-.23-.378*r,.94-.10*r))
            dip=0.
        elif t<3.72:
            r=min(1,(t-1.85)/1.37); r=r*r*(3-2*r)
            wrist=Vector((.296-.01*r,-.608+.326*r,.84+.378*r))
            dip=r
        else:
            r=(t-3.72)/1.28
            wrist=Vector((.286+.024*r,-.282-.144*r,1.218-.213*r))
            dip=1-r
        vec=wrist-shoulder
        bend=Vector((.69,.26,-.65))
        bend=(bend-bend.project(vec)).normalized()
        elbow=(shoulder+wrist)/2 + bend*math.sqrt(max(.002,.325**2-(vec.length*.5)**2))
        for o,a,b,radius in ((arm_upper,shoulder,elbow,.095),(arm_lower,elbow,wrist,.081)):
            q=(b-a).to_track_quat("Z","Y").to_euler()
            key(o,f,loc=(a+b)/2,rot=q,scale=(radius,radius,(b-a).length/2+.033),linear=True)
        key(ea,f,loc=elbow,linear=True)
        key(palm,f,loc=wrist,rot=(wrist-elbow).to_track_quat("Z","Y").to_euler(),linear=True)
        angle=-.48-1.42*dip
        head=wrist+Vector((math.sin(angle)*.29,-math.cos(angle)*.29,.025))
        key(utensil,f,loc=head,rot=(0,0,angle),linear=True)

def lunch(fps):
    g=grp()
    c=cam((.58,-8.8,4.02),(0,0,1.80),3.85)
    box((0,1.67,1.72),(8,.17,3.6),"cream",g,r=.056)
    box((0,1.53,.33),(8,.08,.13),"wood",g,r=.03)
    box((0,.24,.19),(8,4.55,.24),"lightwood",g)
    for x in (-2.9,-1.85,-.85,.20,1.25,2.3):
        box((x,.12,.315),(.024,4.24,.015),"wood",g,r=.006)
    window=grp((-1.33,1.49,1.99),g)
    box((0,0,0),(1.33,.131,1.16),"wood",window,r=.058)
    box((0,-.086,0),(1.18,.073,1.02),"window",window,r=.035)
    for x in (-.29,.25):
        ell((x,-.128,-.28),(.26,.033,.19),"ridge",window)
    box((0,-.154,0),(.061,.052,1.03),"ivory",window,r=.012)
    box((0,-.154,-.10),(1.21,.056,.055),"ivory",window,r=.013)
    box((0,-.12,-.575),(1.45,.29,.071),"lightwood",window,r=.025)
    sideboard=grp((1.49,1.00,.32),g)
    box((0,0,.48),(1.37,.64,.80),"oliveblue",sideboard,r=.083)
    box((0,0,.90),(1.45,.70,.087),"lightwood",sideboard,r=.034)
    for x in (-.32,.32):
        box((x,-.348,.48),(.57,.065,.69),"sage",sideboard,r=.040)
        box((x,-.40,.57),(.20,.044,.039),"steel",sideboard,r=.018)
    for i in range(4):
        lathe((-.39,.07,.946+i*.059),[(.01,0),(.16,0),(.21,.022),(.22,.058),(.20,.060),(.16,.036),(.01,.027)],"ivory",sideboard,n=24)
    vase=grp((.39,.11,.945),sideboard)
    lathe((0,0,0),[(.01,0),(.10,0),(.15,.07),(.145,.20),(.079,.29),(.051,.29),(.059,.17),(.01,.04)],"sand",vase,n=28)
    for i in range(4):
        shoot((i*.039-.059,0,.26),vase,.26+i*.073,i)
    table=grp((-.07,-.59,0),g)
    for x in (-1.50,1.50):
        for y in (-.67,.69):
            box((x,y,.408),(.18,.20,.57),"wood",table,r=.076)
    box((0,0,.689),(3.64,1.81,.154),"lightwood",table,r=.076)
    box((-.06,-.12,.785),(2.40,1.26,.045),"cream",table,r=.02)
    for x in (-1.19,1.07):
        box((x,-.12,.811),(.028,1.15,.013),"sand",table)
    for x,y,color,food in ((-.88,-.17,"ivory","rust"),(.81,-.31,"sage","leaf")):
        dish=grp((x,y,.815),table)
        lathe((0,0,0),[(.01,0),(.192,0),(.256,.060),(.263,.09),(.241,.10),(.211,.076),(.166,.032),(.01,.032)],color,dish,n=32)
        for i in range(9):
            a=i*TAU/9
            o=box((.121*math.cos(a),.122*math.sin(a),.071+i*.002),(.148,.077,.034),food,dish,r=.016)
            o.rotation_euler.z=a
    for y in (-.595,-.665):
        o=box((-.68,y,.829),(.62,.026,.024),"wood",table,r=.011)
        o.rotation_euler.z=-.16
    b=bowl((.00,.03,.814),table,.46)
    key(b,1,loc=(.005,-.47,1.08))
    key(b,round(fps*.89),loc=(.00,.028,.814))
    p=hand((-.30,-.095,.026),b,rot=(.05,0,1.38),sleeve="sage",size=.72)
    visible(p,1,round(fps*1.1))
    box((-.11,.42,.35),(.78,.61,.31),"wood",g,r=.09)
    for x in (-.47,.26):
        box((x,.69,.84),(.090,.09,1.14),"wood",g,r=.033)
    box((-.105,.688,1.32),(.81,.098,.21),"lightwood",g,r=.049)
    a=person((-.14,.42,.28),g,"cloth","night",None,angle=.02,scale=1.08,child=True,seated=True,
             arm_l=((- .29,-.161,.785),(- .285,-.378,.718)),omit_right=True)
    arm_motion(a,fps)
    for i in range(3):
        ell((0,-.176,.76+i*.064),(.021,.013,.023),"wood",a,detail=10)
    st=steam((-.18,-.557,1.16),fps,g,strength=.60)
    st.scale=(.62,.82,.48)
    visible(st,round(fps*.89))
    angle(c,fps,5,(.10,-.12,.21))
