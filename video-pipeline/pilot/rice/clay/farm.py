from props import *


def angle(cam_obj, fps, end, toward=(.08,.21,-.10)):
    v=cam_obj.location.copy()
    key(cam_obj,1,loc=v)
    key(cam_obj,fps*end,loc=v+Vector(toward),linear=True)

def hero(fps,still=False):
    rng.seed(163)
    camera=cam((1.15,-3.60,9.4),(0,.98,0),6.38)
    box((-.02,.01,.052),(4.14,3.36,.105),"cream",r=.05)
    for i,x in enumerate((-1.79,-1.69,1.72,1.82)):
        q=box((x,.01,.11),(.028,3.16,.014),"sand",r=.006)
    bowl((-.30,-.10,.111),scale=1.17)
    s=spoon((1.26,-.56,.133),scale=.92); s.rotation_euler.z=-.27
    if not still:
        steam((-.40,-.08,1.1),fps,strength=1.3)

def seed_insert():
    g=grp()
    box((0,0,.13),(3.08,1.87,.26),"sage",g,r=.13)
    box((0,0,.273),(2.85,1.65,.083),"cream",g,r=.037)
    for i,(x,y,z) in enumerate(((-.47,.30,.38),(-.12,-.11,.40),(.53,.18,.37),(.37,-.29,.38),(-.64,-.20,.35))):
        ell((x,y,z),(.295,.125,.100),["husk","straw","sand"][i%3],g,rot=(0,0,.45+i*.53),detail=16)
    c=cam((1.03,-5.9,7.6),(0,.48,.30),3.5)
    return g,c

def show_insert(original,master,insert,camera,start,end=None):
    key(insert,start-1,loc=(0,0,-40))
    key(insert,start,loc=(0,0,0))
    key(original,start-1,loc=(0,0,0))
    key(original,start,loc=(0,0,-40))
    if start>1:
        scene.timeline_markers.new("Main camera",frame=1).camera=master
    scene.timeline_markers.new("Paddy match cut",frame=start).camera=camera
    if end is not None:
        key(original,end-1,loc=(0,0,-40))
        key(original,end,loc=(0,0,0))
        key(insert,end-1,loc=(0,0,0))
        key(insert,end,loc=(0,0,-40))
        scene.timeline_markers.new("Back to main camera",frame=end).camera=master

def diagram(fps):
    c=cam((.35,-10.0,5.3),(0,0,1.18),7.9)
    table=grp()
    for i,x in enumerate((-2.48,0,2.48)):
        g=grp((x,.08,0),table)
        box((0,0,.14),(2.02,1.67,.26),["oliveblue","sand","sage"][i],g,r=.18)
        box((0,0,.279),(1.89,1.54,.046),"cream",g,r=.024)
        if i==0:
            for j,v in enumerate((-.53,-.22,.31)):
                q=panicle((v,.03,.315),g,1.37+(j%2)*.18,True,-.1+j*.58,True)
                q.rotation_euler.y=(j-1)*.115
        elif i==1:
            heap((0,0,.325),"rice",g,1.06,123,.09)
        else:
            bowl((0,.02,.315),g,.65)
            steam((-.07,.02,.94),fps,g)
        key(g,1,loc=(x,.08,-.09))
        key(g,4+i*2,loc=(x,.08,.05))
        key(g,8+i*2,loc=(x,.08,0))
    key(c,1,loc=c.location.copy()); key(c,round(2.55*fps),loc=c.location.copy())
    key(c,4*fps,loc=(-1.41,-9.81,5.36))
    for f,size in ((1,7.9),(round(2.55*fps),7.9),(4*fps,6.28)):
        c.data.ortho_scale=size
        c.data.keyframe_insert(data_path="ortho_scale",frame=f)
    specimen,close=seed_insert()
    show_insert(table,c,specimen,close,round(3.56*fps)+1)

def hill(pos,parent,color,width,height):
    return ell(pos,(width,width*.65,height),color,parent,detail=20)

def tree(pos,parent=None,scale=1,green="grove"):
    g=grp(pos,parent); g.scale=(scale,)*3
    capsule((0,0,.01),(0,0,.73),.055,"soil",g)
    for j,(x,y,z) in enumerate(((-.15,0,.66),(.14,.04,.73),(-.02,.02,.94),(.02,-.10,.62))):
        ell((x,y,z),(.23,.18,.24),green if j%2 else "olive",g)
    return g

def farm_base(season):
    wet=season!="harvest"
    g=grp()
    box((0,0,.205),(6.65,3.65,.40),"wood",g,r=.22)
    box((0,0,.42),(6.55,3.53,.16),"edge",g,r=.125)
    box((-.32,-.18,.50),(5.57,2.59,.11),"water" if wet else "sand",g,r=.09)
    for x,y,w,h in ((-.29,-1.57,5.9,.21),(-.29,1.15,5.9,.21),(-3.13,-.18,.22,2.7),(2.61,-.18,.27,2.7)):
        box((x,y,.54),(w,h,.14),"grass" if wet else "gold",g,r=.07)
    box((2.95,-.05,.494),(.46,2.91,.06),"sand",g,r=.035)
    for i in range(7):
        l=rng.uniform(.35,.69); x=rng.uniform(-2.2,2)
        z=.561
        if wet:
            box((x,-1.12+i*.283,z),(l,.022,.011),"ripple",g,r=.004)
        else:
            box((x,-1.12+i*.283,z),(l,.033,.011),"edge",g,r=.004)
    hill((-1.66,1.50,.49),g,"sage" if wet else "grass",1.35,.56)
    hill((.94,1.48,.48),g,"oliveblue" if wet else "grass",1.22,.62)
    hill((2.02,1.51,.49),g,"sage",.87,.48)
    for i,(x,s) in enumerate(((-2.6,.53),(-1.95,.65),(.75,.54),(1.55,.65),(2.51,.52))):
        tree((x,1.38,.66 if i in (0,4) else .98),g,s)
    for i in range(18):
        x=rng.uniform(-3.1,2.6); y=rng.choice([-1.58,1.09])+rng.uniform(-.055,.047)
        if rng.random()>.32:
            ell((x,y,.63),(.06,.045,.029),"grove" if wet else "ochre",g)
    return g

def fall_grain(pos,target,color,g,fps,start,stop,scale=.056,count=39):
    for j in range(count):
        f0=start+j*(stop-start)/count
        dur=rng.uniform(.33,.58)
        p=Vector(pos)+Vector((rng.uniform(-.08,.08),rng.uniform(-.12,.12),rng.uniform(-.07,.08)))
        q=Vector(target)+Vector((rng.uniform(-.30,.30),rng.uniform(-.24,.24),rng.uniform(-.01,.06)))
        o=grain(p,color[j%len(color)],g,scale*rng.uniform(.72,1.22),0)
        first=max(1,round(fps*f0)+1); last=round(fps*(f0+dur))+1
        for i in range(first,last+1):
            u=(i-first)/max(1,last-first)
            x,y,z=p.lerp(q,u)
            z=p.z+(q.z-p.z)*u*u
            key(o,i,loc=(x,y,z),rot=(j*.31,u*TAU*.82,j*.83),linear=True)
        visible(o,first,last+1)

def seed(fps):
    c=cam((3.25,-8.9,5.7),(.10,0,1.56),7.55)
    field=grp()
    box((0,0,.08),(6.10,3.02,.16),"sand",field,r=.13)
    for i in range(3):
        hill((-1.7+1.31*i,1.19,.16),field,"sage" if i%2 else "oliveblue",1.09,.56)
    tree((-2.36,1.27,.44),field,scale=.63)
    tree((2.02,1.10,.16),field,scale=.63)
    for x in (-1.12,1.38):
        box((x,.07,.395),(.16,.73,.61),"wood",field,r=.07)
    box((.11,.05,.729),(3.25,1.47,.16),"lightwood",field,r=.07)
    farmer=person((-.77,.56,.17),field,shirt="sage",arm_r=((.39,-.22,1.245),(.35,-.48,1.20)),
                  arm_l=((- .35,-.16,1.15),(- .29,-.39,1.035)),angle=.25,scale=1.19)
    base=tray((.33,-.11,.80),field); base.rotation_euler.z=.04
    grown=tray((.33,-.11,.80),field,seedling=True); grown.rotation_euler.z=.04
    cutoff=round(2.95*fps)+1
    visible(base,1,cutoff)
    visible(grown,cutoff)
    fall_grain((-.15,-.04,1.56),(.21,-.08,1.05),["husk","straw"],field,fps,.63,2.24,.055,28)
    box((-2.10,-.46,.33),(.67,.48,.37),"teal",field,r=.09)
    ell((-2.10,-.46,.53),(.271,.183,.06),"soil",field)
    specimen,close=seed_insert()
    show_insert(field,c,specimen,close,1,round(fps*.51)+1)
    angle(c,fps,5)

def transplanter(pos,parent,fps):
    g=grp(pos,parent)
    rims=[wheel(x,y,.275,.275,g) for x in (-.70,.56) for y in (-.44,.44)]
    box((0,0,.40),(1.88,.91,.19),"heel",g)
    box((.53,0,.65),(.80,.75,.44),"rust",g,r=.125)
    box((.956,0,.67),(.045,.57,.205),"red",g,r=.022)
    for i in (-1,1):
        box((.979,.21*i,.769),(.044,.15,.079),"ivory",g)
        box((.15,.48*i,.43),(.45,.16,.10),"steel",g)
    box((.02,0,.62),(.32,.43,.18),"heel",g)
    pipe([(.33,0,.53),(.37,0,1.04)],.032,"heel",g,False)
    wh=roundtube((.37,0,1.04),.16,.046,"heel",g); wh.rotation_euler.y=.43
    box((-.68,0,.60),(.87,.96,.20),"red",g)
    slope=grp((-.66,0,.68),g); slope.rotation_euler.y=-.34
    q=tray((-.11,0,-.016),slope,True,True)
    key(q,1,loc=(-.74,-.28,.36))
    key(q,round(fps*1.29),loc=(-.11,0,-.016))
    load=hand((-.65,.22,.54),slope,size=.72,rot=(.07,-.23,1.3),sleeve="sage")
    key(load,1,loc=(-.88,.06,.47))
    key(load,round(fps*1.29),loc=(-.24,.31,.116))
    visible(load,1,round(fps*1.42))
    for y in (-.31,0,.31):
        pipe([(-.74,y,.36),(-1.06,y,.19),(-1.14,y,.078)],.031,"steel",g)
    rider=person((.027,0,.57),g,"slate","night","sand",
                 arm_r=((.28,-.18,.89),(.24,-.40,.84)),
                 arm_l=((- .28,-.18,.88),(- .17,-.41,.85)),angle=math.pi/2,scale=.74,seated=True)
    return g,rims

def plant(fps):
    c=cam((3.25,-9.4,6.4),(0,0,1.55),8.75)
    g=farm_base("spring")
    for j in range(2):
        for i in range(10):
            shoot((-2.75+i*.53,.56+j*.35,.55),g,.245,i+j)
    xlo,xhi=-1.72,1.66
    a,wheels=transplanter((xlo,-.39,.55),g,fps)
    for v in wheels:
        key(v,1,rot=(0,0,0)); key(v,6*fps,rot=(0,(xhi-xlo)/.275,0),linear=True)
    key(a,1,loc=(xlo,-.39,.55)); key(a,round(fps*1.44),loc=(xlo,-.39,.55))
    key(a,6*fps,loc=(xhi,-.39,.55),linear=True)
    for i in range(10):
        for j in range(3):
            x=-2.82+i*.378
            q=shoot((x,-.78+j*.343,.55),g,.24,i+j)
            visible(q,1+round(fps*(1.43+i*.45)))
    shot=tray((-2.40,-1.11,.56),g,True,True); shot.scale=(.46,)*3
    helper=person((-2.51,1.12,.56),g,"sage","night","sand",scale=.77,angle=.41)
    angle(c,fps,6,(.18,.02,-.08))

def tend(fps):
    c=cam((3.25,-9.4,6.4),(0,0,1.55),8.75)
    g=farm_base("summer")
    for j in range(6):
        for i in range(10):
            x=-2.66+i*.48+rng.uniform(-.04,.04); y=-1.07+j*.37
            swap=1+round(fps*2.81)
            short=shoot((x,y,.552),g,.24+rng.random()*.06,i+2*j)
            tall=shoot((x,y,.552),g,.62+rng.random()*.12,i+2*j,False)
            visible(short,1,swap)
            visible(tall,swap)
    for y in (-1.36,-.88):
        box((2.38,y,.67),(.11,.11,.40),"wood",g)
    gate=box((2.37,-1.12,.64),(.13,.47,.23),"wood",g,r=.052)
    key(gate,1,loc=(2.37,-1.12,.64)); key(gate,round(fps*1.23),loc=(2.37,-1.12,.88))
    for j in range(7):
        q=box((2.09-j*.127,-1.12,.562),(.24,.026,.014),"ripple",g,r=.006)
        visible(q,round(fps*.8)+1)
        for f in range(2,6*fps,max(2,fps)):
            key(q,f,loc=(2.09-j*.127 + math.sin(f*.6+j*1.5)*.105,-1.12+.021*math.sin(j),.562))
    low=person((2.62,-.49,.55),g,"sage","night","sand",arm_l=((- .30,-.31,1.00),(- .27,-.60,.42)),angle=-.03,scale=.89)
    high=person((2.62,-.49,.55),g,"sage","night","sand",arm_l=((- .30,-.31,1.05),(- .27,-.60,.61)),angle=-.03,scale=.89)
    lifted=round(fps*.83)+1
    visible(low,1,lifted); visible(high,lifted)
    angle(c,fps,6,(.07,.24,-.10))

def ripen(fps):
    c=cam((2.3,-7.4,4.1),(0,0,1.52),5.75)
    g=grp()
    box((0,.04,.13),(4.26,2.46,.28),"edge",g,r=.15)
    box((0,.04,.28),(4.16,2.36,.09),"sage",g,r=.043)
    for j in range(3):
        h=hill((-1.27+1.23*j,1.00,.30),g,"oliveblue",.76,.37)
    for x,y,h,a in ((-1.26,.22,1.54,.21),(-.73,-.1,2.30,.25),(-.12,.49,2.04,-.68),(.29,-.2,2.22,.23),(.98,.12,1.72,1.81),(1.53,.35,1.24,.8)):
        green=panicle((x,y,.318),g,h,False,a,True)
        ripe=panicle((x,y,.318),g,h,True,a,True)
        swap=1+round(fps*2.18)
        visible(green,1,swap)
        visible(ripe,swap)
        key(green,1,rot=(.019,-.024,a)); key(green,swap,rot=(-.021,.02,a))
        key(ripe,swap,rot=(-.021,.02,a)); key(ripe,5*fps,rot=(.031,-.024,a))
    angle(c,fps,5,(.02,.33,-.12))

def combine_machine(pos,parent=None):
    g=grp(pos,parent)
    for y in (-.54,.54):
        box((-.16,y,.24),(1.75,.32,.44),"tire",g,r=.19)
        for x in (-.70,-.39,-.09,.22,.52): wheel(x,y*1.19,.236,.172,g)
    box((-.21,0,.76),(1.70,1.13,.72),"red",g,r=.128)
    box((-.61,.02,1.24),(.70,1.04,.50),"rust",g,r=.10)
    box((-.63,.02,1.51),(.73,1.09,.071),"ivory",g)
    box((.42,0,1.13),(.73,.92,.81),"ivory",g,r=.12)
    box((.801,0,1.28),(.035,.76,.43),"shadowglas",g)
    box((.437,-.465,1.28),(.48,.038,.42),"window",g,r=.058)
    box((.437,.465,1.28),(.48,.038,.42),"window",g,r=.058)
    box((.48,0,1.55),(.78,1.03,.15),"red",g,r=.071)
    box((1.04,0,.32),(.62,1.69,.22),"rust",g,r=.10)
    reel=grp((1.16,0,.59),g)
    for j in range(5):
        a=j*TAU/5
        for y in (-.73,.73):
            capsule((0,y,0),(.22*math.cos(a),y,.22*math.sin(a)),.024,"heel",reel)
        box((.22*math.cos(a),0,.22*math.sin(a)),(.045,1.50,.044),"heel",reel,r=.021)
    for y in (-.86,.86):
        box((1.06,y,.47),(.57,.115,.47),"red",g,r=.06)
    return g,reel

def harvest(fps):
    c=cam((3.25,-9.4,6.4),(0,0,1.55),8.75)
    g=farm_base("harvest")
    for i in range(12):
        for j in range(3):
            x=-2.87+i*.439; y=-.43+j*.477
            a=panicle((x,y,.55),g,rng.uniform(.52,.74),True,.34+.27*j)
            if j < 2 and i<10:
                t=round(fps*max(.14,(i-2)*.34+.14))+1
                visible(a,1,max(2,t))
                q=shoot((x,y,.55),g,.14,i+j)
                visible(q,max(2,t))
    combine,reel=combine_machine((-2.03,-.43,.55),g)
    key(combine,1,loc=(-2.03,-.43,.55))
    key(combine,round(fps*3)+1,loc=(.59,-.43,.55),linear=True)
    key(reel,1,rot=(0,0,0)); key(reel,round(fps*3)+1,rot=(0,16.8,0),linear=True)
    key(combine,fps*6,loc=(.59,-.43,.55))
    truck_pos=(1.10,-1.84,.45)
    l,sw=truck(truck_pos,g,None,"teal")
    l.scale=(.80,)*3
    p=pipe([(-.54,-.41,1.46),(-.29,-1.26,1.50),(.12,-1.86,1.39)],.072,"red",g,False)
    visible(p,round(fps*3.1)+1)
    fall_grain((.12,-1.86,1.39),(.57,-1.84,1.04),["straw","husk"],g,fps,3.24,5.68,.053,42)
    h=heap((.60,-1.84,.998),"husk",g,.40,45,.052)
    visible(h,round(fps*3.70)+1)
    key(h,round(fps*3.70)+1,scale=(.65,)*3)
    key(h,fps*6,scale=(1,)*3)
    angle(c,fps,6,(.03,.16,-.04))
