from farm import *


def dryer_ribs(pos,g):
    for i in range(10):
        ring=roundtube((pos[0],pos[1],pos[2]+i*.081),.711,.019,"sage",g)

def dryer_room(g):
    ground=box((0,0,.115),(6.12,3.42,.22),"lightwood",g,r=.15)
    box((0,1.52,.89),(5.88,.24,1.45),"cream",g,r=.15)
    for i in range(8):
        box((-2.64+i*.74,1.38,1.0),(.024,.034,1.12),"sand",g,r=.01)
    box((0,1.37,1.26),(5.63,.041,.058),"sage",g)
    box((0,1.40,.38),(5.62,.057,.20),"sage",g)
    for z in (.54,1.19):
        box((1.67,1.360,z),(1.19,.068,.027),"slate",g)
    label3d("정미소",(1.66,1.34,.875),.31,"brown",g)
    return ground

def dry(fps):
    g=grp()
    c=cam((2.85,-9.31,5.6),(0,0,1.68),7.95)
    dryer_room(g)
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
    c=cam((.22,-9.26,5.77),(0,0,1.39),7.94)
    box((0,0,.11),(6.66,3.05,.22),"lightwood",g,r=.16)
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
    box((0,0,.12),(5.5,2.95,.24),"lightwood",package,r=.15)
    box((0,1.25,.95),(5.2,.19,1.4),"cream",package,r=.13)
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
    insert=cam((.78,-7.55,4.63),(0,0,1.47),6.62)
    scene.timeline_markers.new("Milling table",frame=1).camera=c
    scene.timeline_markers.new("Bagging",frame=cut).camera=insert
    g.location=(0,0,0); key(g,cut-1,loc=(0,0,0)); key(g,cut,loc=(0,0,-40))
    package.location=(0,0,0); key(package,cut-1,loc=(0,0,-40)); key(package,cut,loc=(0,0,0))
    angle(c,fps,7,(0,.15,-.08))

def storefront(g):
    box((0,0,.118),(6.84,3.63,.237),"sand",g,r=.19)
    box((0,-.89,.253),(6.68,1.12,.061),"night",g)
    box((0,-.321,.265),(6.63,.11,.074),"steel",g)
    for i in range(7):
        box((-.175+i*.55,-1.10,.290),(.248,.051,.019),"cream",g,r=.009)
    box((.23,.58,.305),(5.63,1.92,.138),"lightwood",g)
    box((.34,.88,1.054),(4.14,1.52,1.58),"cream",g,r=.150)
    box((.34,.88,1.84),(4.23,1.54,.13),"sage",g)
    box((.35,.077,.939),(3.81,.141,.98),"oliveblue",g,r=.071)
    box((.97,-.010,.903),(1.72,.073,.724),"shadowglas",g)
    box((.97,-.052,.903),(1.58,.057,.622),"window",g)
    box((.90,-.088,.903),(.053,.033,.627),"steel",g)
    box((.98,-.103,.744),(1.57,.023,.041),"steel",g)
    box((-.95,-.019,.808),(.66,.11,1.051),"teal",g,r=.065)
    box((-.95,-.085,.938),(.479,.026,.63),"window",g,r=.041)
    box((-.69,-.105,.76),(.044,.035,.175),"cream",g)
    box((.34,-.022,1.547),(2.67,.17,.337),"cream",g,r=.086)
    label3d("동네 쌀가게",(.34,-.119,1.556),.27,"brown",g)
    for i in range(13):
        o=box((-1.56+i*.29,-.249,1.31),(.279,.56,.081),"rust" if i%2==0 else "ivory",g,r=.027)
        o.rotation_euler.x=.214
        box((-1.56+i*.29,-.504,1.251),(.275,.078,.115),"rust" if i%2==0 else "ivory",g,r=.033)
    sack((1.58,-.14,.372),g,.63,-.107)
    sack((1.94,-.12,.376),g,.67,.13)
    tree((-2.55,.29,.349),g,.85)
    tree((2.83,.35,.35),g,.69)

def room(g,table=True):
    box((0,.12,.108),(6.25,3.58,.218),"sage",g,r=.16)
    box((0,1.49,1.16),(5.72,.182,1.93),"cream",g,r=.16)
    for i in range(8):
        box(((i-3.5)*.697,1.389,1.419),(.678,.033,.593),"ivory",g,r=.04)
    box((.05,1.32,1.88),(5.50,.155,.067),"lightwood",g)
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
        box((0,.20,.50),(4.68,1.76,.69),"sage",g,r=.09)
        for i in range(4):
            box((-.80+i*.53,-.704,.52),(.48,.092,.486),"oliveblue",g,r=.053)
            box((-.80+i*.53,-.764,.595),(.17,.055,.047),"steel",g)
        box((0,.19,.883),(4.88,1.92,.105),"lightwood",g,r=.049)
    return g

def deliver(fps):
    c=cam((3.63,-8.85,5.33),(0,0,1.62),8.14)
    road=farm_base("harvest")
    box((0,-1.58,.61),(6.50,.69,.10),"night",road,r=.052)
    for x in (-2.73,-1.87,-1.01,-.15,.71,1.57,2.43):
        box((x,-1.65,.672),(.35,.034,.014),"cream",road,r=.006)
    for j in range(3):
        for i in range(8):
            shoot((-2.66+i*.62,-.70+j*.58,.56),road,.14,i+j)
    carrier,tires=truck((-.69,-1.60,.66),road,"bags","teal")
    carrier.scale=(.73,)*3
    street_start=1+round(fps*.92)
    key(carrier,1,loc=(-1.41,-1.60,.66)); key(carrier,street_start,loc=(2.26,-1.60,.66),linear=True)
    for q in tires:
        key(q,1,rot=(0,0,0)); key(q,street_start,rot=(0,14.6,0),linear=True)
    visible(road,1,street_start)
    street=grp()
    storefront(street)
    v,w=truck((-2.42,-.92,.284),street,"bags","teal")
    v.scale=(.69,)*3
    key(v,street_start,loc=(-2.96,-.92,.287)); key(v,round(fps*2.24),loc=(.19,-.92,.287))
    for q in w:
        key(q,street_start,rot=(0,0,0)); key(q,round(fps*2.24),rot=(0,12.7,0))
    customer=person((-.50,-.32,.362),street,shirt="cloth",pants="night",hat=None,angle=-.24,scale=.66,
                    arm_l=((- .26,-.18,1.14),(- .17,-.35,1.04)),
                    arm_r=((.32,-.18,1.18),(.17,-.35,1.04)))
    key(customer,round(fps*2.53),loc=(-.50,-.33,.362))
    key(customer,round(fps*3.31),loc=(-.88,-.24,.362),rot=(0,0,-.43))
    sack((0,-.475,.757),customer,.84)
    interior=room(grp())
    b=grp((.26,-.24,1.02),interior); sack((0,0,0),b,1.18,-.08)
    sleeve=hand((.23,-.22,.86),b,rot=(.4,0,-1.38),sleeve="cloth")
    cut=round(fps*3.41)+1
    visible(street,street_start,cut); visible(interior,cut)
    key(b,cut,loc=(.26,-.24,1.36)); key(b,cut+4,loc=(.26,-.24,.949))
    visible(sleeve,cut,cut+7)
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
    c=cam((3.17,-8.09,5.69),(0,0,1.67),7.71)
    g=room(grp())
    box((-1.80,-.06,.943),(1.14,.94,.072),"slate",g,r=.065)
    wash=bowl((-1.80,-.08,.972),g,.40,False,True)
    ell((-1.80,-.08,1.20),(.413,.411,.031),"water",g)
    for i in range(28):
        a=TAU*rng.random(); rr=.314*math.sqrt(rng.random())
        grain((-1.8+rr*math.sin(a),-.08+rr*math.cos(a),1.223),"ivory",g,rng.uniform(.038,.062),a)
    pipe([(-1.80,.37,1.0),(-1.80,.37,1.61),(-1.80,.27,1.75),(-1.80,.02,1.75),(-1.80,-.025,1.66)],.039,"steel",g)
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
    g=room(grp(),table=False)
    c=cam((3.01,-8.46,5.45),(0,0,1.61),7.5)
    table=grp((-.07,-.59,0),g)
    for x in (-1.50,1.50):
        for y in (-.67,.69):
            box((x,y,.408),(.18,.20,.57),"wood",table,r=.076)
    box((0,0,.689),(3.64,1.81,.154),"lightwood",table,r=.076)
    box((-.06,-.12,.785),(2.02,1.26,.045),"cream",table,r=.02)
    for x in (-.92,.84): box((x,-.12,.811),(.024,1.15,.017),"sand",table)
    b=bowl((.00,.03,.814),table,.46)
    key(b,1,loc=(.005,-.47,1.08))
    key(b,round(fps*.89),loc=(.00,.028,.814))
    p=hand((-.46,-.06,.36),b,rot=(.05,0,1.25),sleeve="sage")
    visible(p,1,round(fps*1.1))
    box((-.11,.42,.35),(.78,.61,.31),"wood",g,r=.12)
    a=person((-.14,.42,.28),g,"cloth","night",None,angle=.02,scale=1.08,child=True,seated=True,
             arm_l=((- .29,-.161,.785),(- .285,-.378,.718)),omit_right=True)
    arm_motion(a,fps)
    st=steam((-.1,-.59,1.26),fps,g)
    visible(st,round(fps*.89))
    angle(c,fps,5,(.10,-.12,.21))
