from props import *
from terrain import landscape,paddy_rows


def angle(cam_obj, fps, end, toward=(.08,.21,-.10)):
    v=cam_obj.location.copy()
    key(cam_obj,1,loc=v)
    key(cam_obj,fps*end,loc=v+Vector(toward),linear=True)

def hero(fps,still=False):
    rng.seed(163)
    cam((.76,-1.95,10),(0,.95,.1),5.18)
    box((0,-.51,.045),(6.2,3.14,.12),"cream",r=.055)
    for y in (-1.94,-1.86,.86,.93):
        box((0,y,.106),(6.10,.023,.013),"sand",r=.006)
    bowl((-.36,-.31,.115),scale=1.23)
    s=spoon((1.34,-.66,.134),scale=.99); s.rotation_euler.z=-.23
    if not still:
        steam((-.40,-.33,1.19),fps,strength=.86)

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
    c=cam((.35,-9.8,5.5),(0,0,1.26),6.78)
    table=grp()
    box((0,-.37,.032),(9.8,3.46,.12),"lightwood",table,r=.06)
    for y in (-1.87,-1.78,1.10):
        box((0,y,.097),(9.72,.025,.01),"wood",table,r=.004)
    for i,x in enumerate((-2.13,0,2.13)):
        g=grp((x,.08,0),table)
        box((0,0,.17),(1.82,1.67,.23),["oliveblue","sand","sage"][i],g,r=.128)
        box((0,0,.294),(1.65,1.49,.039),"cream",g,r=.019)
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
    for f,size in ((1,6.78),(round(2.55*fps),6.78),(4*fps,5.92)):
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

def paddy(season):
    dry=season=="harvest"
    g=grp()
    landscape(g,dry)
    ground="husk" if dry else "earth"
    box((0,-2.2,.39),(17,11.3,.32),ground,g,r=.06)
    box((-.40,.39,.524),(9.1,3.8,.067),"sand" if dry else "water",g,r=.03)
    for y in (2.35,-1.46):
        box((-.45,y,.547),(10,.23,.13),"ochre" if dry else "grass",g,r=.058)
    box((2.91,.3,.544),(.55,4.18,.12),ground,g,r=.06)
    if not dry:
        for i in range(31):
            x=rng.uniform(-4.7,4.5); y=rng.uniform(-1.31,2.2)
            if abs(x-2.91)<.37:
                continue
            box((x,y,.559),(rng.uniform(.16,.37),.018,.008),"ripple",g,r=.003)
        box((3.29,.28,.55),(.21,3.45,.067),"deep",g,r=.018)
    return g

def field_camera(size=6.05):
    return cam((.74,-11.5,4.25),(0,0,1.92),size)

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
    c=cam((1.12,-8.9,5.2),(.14,0,1.71),5.32)
    field=grp()
    landscape(field)
    box((0,-.18,.077),(15,9,.15),"sand",field,r=.063)
    paddy_rows(field,-5,5,1.45,3.4,.155,.28,.21,False,865)
    tree((-2.35,1.75,.15),field,scale=.88)
    tree((2.49,2.34,.15),field,scale=.65)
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
    for j in range(3):
        t=tray((1.94,.17,.157+j*.14),field,seedling=j==2,compact=True)
        t.scale=(.74,)*3
        t.rotation_euler.z=-.08+j*.055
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
    c=field_camera(5.87)
    g=paddy("spring")
    paddy_rows(g,-5,5,.69,2.22,.553,.28,.31)
    paddy_rows(g,-5,5,-6.25,-1.65,.545,.30,.28)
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
    c=cam((2.44,-10,5.35),(.45,0,1.94),5.99)
    g=paddy("summer")
    box((4.07,-1.10,.55),(3.21,.46,.10),"deep",g,r=.04)
    box((3.89,-1.10,.606),(2.93,.32,.032),"water",g,r=.018)
    swap=1+round(fps*2.81)
    for bounds,seed in (((-5,2.16,-1,2.20),641),((-5,5.3,-6.35,-1.74),841)):
        short=paddy_rows(g,*bounds,.554,.27,.32,seed=seed)
        tall=paddy_rows(g,*bounds,.554,.27,.71,seed=seed)
        visible(short,1,swap); visible(tall,swap)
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
    c=cam((.97,-7.4,3.8),(0,0,1.75),4.3)
    g=paddy("harvest")
    swap=1+round(fps*2.18)
    wide=(-5,5,.78,4.1)
    visible(paddy_rows(g,*wide,.555,.19,.69),1,swap)
    visible(paddy_rows(g,*wide,.555,.19,.70,ripe=True),swap)
    for position in ((-5,-1.42,-2.8,.8),(1.46,5,-2.8,.8),(-1.42,1.46,-3.5,-1.47)):
        visible(paddy_rows(g,*position,.555,.18,.48),1,swap)
        visible(paddy_rows(g,*position,.555,.18,.55,ripe=True),swap)
    for x,y,h,a in ((-1.26,.22,1.54,.21),(-.73,-.1,2.30,.25),(-.12,.49,2.04,-.68),(.29,-.2,2.22,.23),(.98,.12,1.72,1.81),(1.53,.35,1.24,.8)):
        green=panicle((x,y,.558),g,h*.82,False,a,True)
        ripe=panicle((x,y,.558),g,h*.82,True,a,True)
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
    box((.437,-.465,1.28),(.53,.041,.43),"night",g,r=.058)
    box((.437,-.493,1.28),(.45,.023,.355),"shadowglas",g,r=.039)
    cab_driver((.414,-.525,1.12),g,"rust","sand",.95)
    box((.437,.465,1.28),(.48,.038,.42),"window",g,r=.058)
    box((.48,0,1.55),(.78,1.03,.15),"red",g,r=.071)
    for y in (-.578,.578):
        box((-.44,y,.79),(.87,.045,.47),"rust",g,r=.04)
        for i in range(6):
            box((-.47,y*1.043,.665+i*.049),(.55,.022,.019),"red",g,r=.009)
        box((.11,y*.94,.55),(.34,.093,.066),"steel",g,r=.016)
        box((.45,y*.80,1.40),(.058,.097,.084),"ivory",g,r=.019)
    box((1.04,0,.32),(.62,1.69,.22),"rust",g,r=.10)
    reel=grp((1.16,0,.59),g)
    for j in range(5):
        a=j*TAU/5
        for y in (-.73,.73):
            capsule((0,y,0),(.22*math.cos(a),y,.22*math.sin(a)),.024,"heel",reel)
        box((.22*math.cos(a),0,.22*math.sin(a)),(.045,1.50,.044),"heel",reel,r=.021)
    for y in (-.86,.86):
        box((1.06,y,.47),(.57,.115,.47),"red",g,r=.06)
    for i in range(11):
        y=(i-5)*.137
        capsule((1.18,y,.25),(1.43,y,.247),.028,"steel",g)
    for y in (-.77,.77):
        capsule((1.18,y,.335),(1.58,y,.205),.052,"red",g)
    return g,reel

def harvest(fps):
    c=field_camera()
    g=paddy("harvest")
    row=lambda x0,x1,y0,y1,z,seed: paddy_rows(g,x0,x1,y0,y1,z,.18,.49,True,seed)
    row(-5,5,1.00,2.33,.56,746)
    row(-5,5,2.51,3.69,.55,224)
    row(-5,-2.9,-1.31,.82,.55,745)
    row(2.18,5.2,-1.31,.82,.55,666)
    row(-5,5,-6.25,-2.58,.55,987)
    a0,a1,y,z=-1.96,.52,.12,.545
    stop=round(fps*2.92)+1
    for i in range(18):
        x=a0+1.02+i*.17
        strip=row(x,x+.18,-.59,.83,.553,900+i)
        stubble=paddy_rows(g,x,x+.18,-.59,.83,.553,.18,.115,False,900+i)
        f=1+max(1,round((stop-1)*min(1,(x-a0-1.10)/(a1-a0))))
        if x<a1+1.42:
            visible(strip,1,f)
            visible(stubble,f)
        else:
            visible(stubble,stop+fps*6)
    machine,reel=combine_machine((a0,y,z),g)
    key(machine,1,loc=(a0,y,z))
    key(machine,stop,loc=(a1,y,z),linear=True)
    key(reel,1,rot=(0,0,0)); key(reel,stop,rot=(0,16.8,0),linear=True)
    truck_pos=(1.04,-1.89,.54)
    l,sw=truck(truck_pos,g,None,"cream")
    l.scale=(.78,)*3
    key(l,round(fps*1.23)+1,loc=(-1.03,-1.89,.54))
    key(l,stop,loc=truck_pos,linear=True)
    for wheel_rig in sw:
        key(wheel_rig,round(fps*1.23)+1,rot=(0,0,0))
        key(wheel_rig,stop,rot=(0,8.8,0),linear=True)
    auger=grp((-.36,-.28,1.37),machine)
    pipe([(0,0,0),(.10,-.76,.16),(.44,-1.73,.12)],.094,"red",auger,False)
    box((.44,-1.73,.074),(.185,.25,.154),"tire",auger,r=.045)
    unfold=stop+round(fps*.32)
    key(auger,stop,rot=(0,0,-1.49))
    key(auger,unfold,rot=(0,0,0),linear=True)
    mouth=(a1+.08,y-2.01,z+1.43)
    bed=(.63,-1.89,1.09)
    fall_grain(mouth,bed,["straw","husk"],g,fps,3.38,5.72,.048,60)
    h=heap(bed,"husk",g,.43,65,.047)
    visible(h,round(fps*3.81)+1)
    key(h,round(fps*3.81)+1,scale=(.49,)*3)
    key(h,fps*6,scale=(1,)*3)
    angle(c,fps,6,(.08,.04,-.05))
