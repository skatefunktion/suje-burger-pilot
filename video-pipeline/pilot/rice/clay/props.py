from clay import *

def tray(pos, parent=None, seedling=False, compact=False):
    g=grp(pos,parent)
    x,y=(1.25,.80) if compact else (2.22,1.30)
    box((0,0,.09),(x,y,.18),"heel",g,r=.10)
    box((0,0,.195),(x-.11,y-.10,.085),"soil",g)
    for i in range(7):
        for j in range(4):
            a=(i-3)*x/7; b=(j-1.5)*y/4
            box((a,b,.217),(x/7-.024,y/4-.024,.05),"edge",g,r=.032)
            if seedling:
                shoot((a,b,.23),g,.28 if compact else .48,i+j)
            else:
                for k in range(2):
                    grain((a+.056*(k-.5),b+.017*((i+j)%3-1),.251),"husk",g,.068, i+j+k*.4)
    return g

def shoot(pos,parent=None,h=.55,i=0,young=True):
    g=grp(pos,parent); g.rotation_euler.z=(i*1.41)%TAU
    cols=["leaf","grove","tip"]
    for j in range(3):
        k=TAU*j/3+i*.4
        spread=h*(.53 if j else .28)
        length=h*(.79+.13*j)
        xo=math.cos(k)*spread; yo=math.sin(k)*spread
        pts=[(0,0,0),(xo*.14,yo*.18,length*.35),(xo*.65,yo*.6,length*.84),(xo,yo,length)]
        if not young: pts[-1]=(xo,yo,length*.94)
        pipe(pts, .023 if h < .72 else .033,cols[j],g,True)
        tip=ell((xo*.88,yo*.88,length*.95),(.022,.014,.095),cols[j],g,detail=6)
        tip.rotation_euler=(Vector(pts[-1])-Vector(pts[-2])).to_track_quat("Z","Y").to_euler()
    return g

def panicle(pos,parent=None,h=1.25,ripe=True,angle=0,macro=False):
    g=grp(pos,parent); g.rotation_euler.z=angle
    stem="gold" if ripe else "grove"
    seed="straw" if ripe else "tip"
    thick=.037 if macro else .024
    if ripe:
        points=[(0,0,0),(.055*h,0,.4*h),(.18*h,0,.83*h),(.39*h,0,.92*h),(.54*h,0,.83*h)]
    else:
        points=[(0,0,0),(.025*h,0,.44*h),(.094*h,0,.78*h),(.18*h,0,1.02*h)]
    pipe(points,thick,stem,g)
    shoot((0,0,.10*h),g,.67*h,int(h*13),False)
    for i in range(6 if macro else 5):
        u=i/5
        cx=(.18+.36*u)*h if ripe else (.08+.10*u)*h
        cz=(.84+.09*math.sin(math.pi*u))*h if ripe else (.74+.27*u)*h
        for direction in (-1,1):
            dx=(.105-.05*u)*h; dy=direction*(.113-.029*u)*h
            ez=cz+(.075 if not ripe else -.107)*h
            pipe([(cx,0,cz),(cx+dx*.45,dy*.55,cz),(cx+dx,dy,ez)],thick*.41,stem,g,False)
            for j in range(3 if macro else 2):
                v=(j+1)/3
                p=(cx+dx*v,dy*v,cz+(ez-cz)*v)
                o=grain(p,seed,g,h*(.053 if macro else .055),0)
                o.rotation_euler=(0,.76 if ripe else -.95,direction*.88)
    return g

def heap(pos,kind,parent=None,size=1,n=105,s=.10):
    g=grp(pos,parent)
    tones={"husk":["husk","straw","sand"],"bran":["bran","edge","sand"],"rice":["rice","ivory","cream"]}
    cols=tones[kind]
    ell((0,0,.055*size),(size*.76,size*.55,size*.19),cols[0],g)
    for i in range(n):
        r=math.sqrt(rng.random()); a=rng.uniform(0,TAU)
        z=(.015+.215*math.sqrt(1-r*r))*size+rng.uniform(-.019,.02)
        grain((.75*size*r*math.cos(a),.54*size*r*math.sin(a),z),rng.choice(cols),g,s*rng.uniform(.82,1.25),rng.random()*TAU)
    return g

def bowl(pos,parent=None,scale=1,filled=True,washer=False):
    g=grp(pos,parent); g.scale=(scale,)*3
    shape=[(.0001,.035),(.45,.035),(.49,.048),(.51,.095),(.60,.115),(.79,.18),
           (.97,.29),(1.10,.43),(1.19,.62),(1.205,.70),(1.20,.735),(1.175,.756),
           (1.143,.746),(1.128,.721),(1.119,.65),(1.055,.48),(.94,.35),
           (.77,.24),(.57,.19),(.35,.18),(.0001,.18)]
    lathe((0,0,0),shape,"sage" if washer else "ivory",g,n=72)
    points=[(1.185,.610),(1.19,.635),(1.194,.654)]
    lathe((0,0,0),points,"oliveblue" if washer else "sage",g,n=72)
    if filled:
        ell((0,0,.585),(1.067,1.067,.385),"rice",g,detail=20)
        num=245
        for n in range(num):
            h=.12+(1-.12)*(n+.5)/num
            a=n*2.39996
            r=math.sqrt(1-h*h)
            s=rng.uniform(.075,.112)
            grain((1.055*r*math.cos(a),1.055*r*math.sin(a),.585+.385*h),
                  rng.choices(["rice","ivory","cream"],[8,2,.5])[0],g,s,a+rng.uniform(-2,2),True)
    return g

def spoon(pos,parent=None,scale=1,food=False):
    g=grp(pos,parent); g.scale=(scale,)*3
    ell((0,0,.018),(.185,.285,.063),"steel",g,detail=20)
    ell((0,.014,.051),(.155,.246,.037),"clear",g,detail=16)
    box((0,.585,.018),(.109,.92,.055),"steel",g,r=.027)
    if food: heap((0,0,.065),"rice",g,.19,16,.033)
    return g

def steam(pos,fps,parent=None,strength=1):
    g=grp(pos,parent)
    whites=mat("rice",.24)
    for j in range(3):
        k=grp(((j-1)*.29,0,.04*j),g)
        cu=bpy.data.curves.new("steam wisp","CURVE")
        cu.dimensions="3D"; cu.resolution_u=12; cu.bevel_depth=.021*strength; cu.bevel_resolution=3
        cu.materials.append(whites)
        sp=cu.splines.new("BEZIER"); sp.bezier_points.add(4)
        for i,p in enumerate(sp.bezier_points):
            p.co=(math.sin(i*1.5+j)*.104,0,i*.18+.015*j)
            p.handle_left_type="AUTO"; p.handle_right_type="AUTO"
            p.radius=[.15,1.1,.84,.48,.05][i]
        put(cu,(0,0,0),whites,k)
        for p in range(5):
            key(k,1+round(fps*(p*2.1)),loc=((j-1)*.29+(-1)**p*.10,.035*j,.04*j+(p%2)*.17),rot=(0,.12*(-1)**p,0))
    return g

def person(pos,parent=None,shirt="sage",pants="night",hat="sand",arm_r=None,arm_l=None,
           angle=0,scale=1,child=False,seated=False,omit_right=False):
    p=grp(pos,parent); p.rotation_euler.z=angle; p.scale=(scale,)*3
    h=.58 if seated else .94
    for side in (-1,1):
        xx=side*.125
        box((xx,-.074,.089),(.197,.326,.174),"heel",p,r=.082)
        if seated:
            capsule((xx,-.27,.14),(xx,-.27,.39),.088,pants,p)
            capsule((xx,-.27,.44),(xx,.015,.51),.105,pants,p)
        else:
            capsule((xx,0,.16),(xx,0,.59),.089,pants,p)
            capsule((xx,0,.52),(xx,0,h-.06),.111,pants,p)
    box((0,.01,h-.033),(.48,.275,.249),pants,p,r=.115)
    box((0,0,h+.207),(.59,.335,.589),shirt,p,r=.144)
    box((0,-.173,h+.19),(.023,.022,.46),"grove" if shirt=="sage" else "lightwood",p,r=.01)
    for x in (-.15,.15):
        box((x,-.175,h+.27),(.137,.022,.105),shirt,p,r=.023)
    ell((0,0,h+.51),(.112,.105,.141),"skin",p)
    ell((0,.008,h+.736),(.212 if child else .186,.173,.238 if child else .207),"skin",p)
    ell((0,.065,h+.793),(.191 if child else .183,.155,.181),"hair",p)
    ell((-.040,-.060,h+.869),(.165,.116,.073),"hair",p,rot=(0,.19,0))
    for sign in (-1,1):
        ell((sign*.179,-.008,h+.727),(.042,.046,.068),"skin",p)
        ell((sign*.071,-.154,h+.754),(.020,.014,.022),"ink",p,detail=8)
        ell((sign*.115,-.143,h+.699),(.031,.014,.012),"blush",p,detail=8)
    ell((0,-.164,h+.715),(.037,.034,.028),"skin",p,detail=8)
    pipe([(-.032,-.162,h+.671),(0,-.168,h+.667),(.033,-.162,h+.674)],.0075,"coffee",p)
    if hat:
        roundtube((0,.003,h+.908),.257,.045,hat,p)
        ell((0,.027,h+.942),(.177,.161,.104),hat,p)
        roundtube((0,.027,h+.936),.178,.028,"coffee",p)
    hands=[]
    for s,pose in ((-1,arm_l),(1,arm_r)):
        if s==1 and omit_right:
            continue
        shoulder=(s*.262,-.004,h+.393)
        elbow,wrist=pose or ((s*.325,-.033,h+.171),(s*.298,-.062,h-.052))
        capsule(shoulder,elbow,.099,shirt,p)
        ell(elbow,(.093,.091,.086),shirt,p)
        capsule(elbow,wrist,.083,shirt,p)
        q=Vector(wrist)+(Vector(wrist)-Vector(elbow)).normalized()*.04
        hand=ell(q,(.075,.061,.091),"skin",p,detail=8)
        hand.rotation_euler=(q-Vector(elbow)).to_track_quat("Z","Y").to_euler()
        hands.append(hand)
    return p

def hand(pos,parent=None,color="skin",size=1,rot=(0,0,0),sleeve="cloth"):
    g=grp(pos,parent); g.rotation_euler=rot; g.scale=(size,)*3
    capsule((0,.77,.03),(0,.25,.065),.126,sleeve,g)
    box((0,.22,.058),(.261,.16,.211),sleeve,g,r=.079)
    ell((0,.07,.047),(.112,.22,.090),color,g)
    for i,dx in enumerate((-.074,-.026,.025,.066)):
        ell((dx,-.099+.014*abs(1.5-i),.044),(.034,.116-.009*i,.036),color,g)
    ell((.10,-.018,-.009),(.055,.106,.052),color,g,(0,0,.33))
    return g

def wheel(x,y,z,r,parent):
    g=grp((x,y,z),parent)
    w=roundtube((0,0,0),r,r*.61,"tire",g); w.rotation_euler.x=math.pi/2
    for s in (-1,1):
        h=roundtube((0,s*r*.32,0),r*.62,.045,"steel",g); h.rotation_euler.x=math.pi/2
        q=roundtube((0,s*r*.36,0),r*.29,.039,"heel",g); q.rotation_euler.x=math.pi/2
    for i in range(12):
        a=i*TAU/12
        box((r*.96*math.sin(a),0,r*.96*math.cos(a)),(r*.21,r*.72,r*.145),"tire",g,r=.015).rotation_euler.y=a
    return g

def cab_driver(pos,parent,shirt,hat,scale=1):
    g=grp(pos,parent)
    g.scale=(scale,)*3
    ell((-.046,0,.075),(.077,.026,.078),shirt,g)
    ell((-.046,0,.176),(.054,.028,.061),"skin",g)
    ell((-.064,.002,.195),(.046,.027,.041),"hair",g)
    ell((-.023,-.013,.199),(.061,.023,.028),hat,g)
    ell((-.011,-.026,.180),(.008,.007,.010),"ink",g)
    capsule((-.017,-.003,.104),(.085,-.005,.088),.019,shirt,g)
    wheel=roundtube((.092,-.002,.111),.035,.015,"tire",g)
    wheel.rotation_euler.x=math.pi/2

def truck(pos,parent=None,load="husk",color="teal",angle=0):
    g=grp(pos,parent); g.rotation_euler.z=angle
    box((0,0,.38),(2.78,.97,.22),"heel",g)
    sw=[]
    for x in (-.94,.87):
        for y in (-.47,.47): sw.append(wheel(x,y,.30,.30,g))
    box((.92,0,.78),(1.02,1.01,.83),color,g,r=.133)
    box((.92,0,1.27),(.79,.94,.31),color,g,r=.119)
    box((1.33,0,1.125),(.13,.83,.33),"shadowglas",g,r=.049)
    box((1.376,0,1.135),(.085,.74,.251),"window",g,r=.042)
    for y in (-1,1):
        box((.90,y*.484,1.14),(.61,.045,.310),"night",g,r=.05)
        box((.90,y*.516,1.14),(.54,.023,.259),"shadowglas",g,r=.039)
        box((.90,y*.515,.83),(.193,.035,.041),"steel",g)
        box((1.25,y*.616,1.09),(.155,.111,.131),"heel",g)
        box((1.41,y*.335,.727),(.095,.205,.126),"ivory",g)
        box((.66,y*.513,.857),(.024,.019,.241),"sand" if color=="cream" else "deep",g,r=.008)
    cab_driver((.931,-.54,1.015),g,"slate","night",.91)
    box((1.433,0,.61),(.148,1.0,.128),"steel",g)
    box((1.45,0,.80),(.035,.29,.075),"heel",g)
    box((-.49,0,.58),(1.79,1.13,.19),color,g)
    for y in (-.575,.575):
        box((-.50,y,.755),(1.81,.100,.315),color,g,r=.044)
        box((-.50,y*1.07,.735),(1.58,.036,.047),"sage",g)
    for x in (-1.38,.39): box((x,0,.76),(.12,1.13,.32),color,g)
    if load=="husk": heap((-.53,0,.70),"husk",g,.74,78,.075)
    if load=="bags":
        for i in range(3):
            sack((-1.07+i*.45,(-1)**i*.19,.70),g,.43,i*.12)
    return g,sw

def sack(pos,parent=None,scale=1,tilt=0):
    g=grp(pos,parent); g.scale=(scale,)*3; g.rotation_euler.y=tilt
    box((0,0,.39),(.73,.31,.76),"cream",g,r=.15)
    ell((0,0,.595),(.353,.162,.242),"cream",g)
    box((0,0,.792),(.565,.124,.075),"husk",g,r=.031)
    box((0,-.153,.418),(.584,.038,.275),"sage",g,r=.045)
    label3d("쌀",(0,-.178,.421),.20,"brown",g)
    return g

def cooking_pot(pos,parent=None,withrice=False):
    g=grp(pos,parent)
    box((0,0,.32),(1.48,1.36,.67),"ivory",g,r=.275)
    box((0,-.668,.432),(.73,.101,.307),"sage",g,r=.074)
    box((0,-.733,.461),(.35,.061,.123),"heel",g,r=.039)
    for i in (-1,1):
        ell((i*.240,-.737,.405),(.033,.017,.035),"rust",g,detail=8)
    b=bowl((0,.02,.398),g,.45,withrice,True)
    if not withrice:
        ell((0,.02,.712),(.476,.476,.037),"water",g,detail=22)
    lid=grp((0,.44,.65),g)
    box((0,-.44,.070),(1.43,1.33,.266),"sage",lid,r=.127)
    box((0,-.60,.208),(.47,.30,.097),"oliveblue",lid,r=.041)
    ell((0,-.10,.212),(.080,.078,.040),"heel",lid)
    return g,lid
