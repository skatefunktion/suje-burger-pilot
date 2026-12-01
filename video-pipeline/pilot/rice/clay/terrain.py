from clay import *


def landscape(g, dry=False):
    box((0,15,2.9),(42,.22,5.9),"paper",g)
    for x,y,z,w,h,color in (
        (-5,8,.22,5.3,1.27,"distantridge"), (1.6,8.4,.25,5.9,1.30,"distantridge"),
        (6.1,7.5,.29,3.24,1.11,"ridge"), (-4.8,7.2,.34,3.7,.83,"ridge"),
        (.2,7.1,.37,3.42,.77,"oliveblue"), (3.9,6.9,.39,3.1,.72,"sage"),
    ):
        ell((x,y,z),(w,w*.5,h),color,g,detail=24)
    box((0,7.4,.42),(27,10,.14),"husk" if dry else "grass",g,r=.06)
    for i in range(7):
        strip=box((0,3.75+i*.55,.51),(18,.29,.045),("gold","sand")[i%2] if dry else ("grass","leaf")[i%2],g)
        strip.rotation_euler.z=.075
    for x,y,w,h in ((-2.5,5.9,.55,.22),(.92,6.1,.72,.28),(1.9,6.21,.29,.19),(3.2,6.7,.36,.21)):
        box((x,y,.48+h/2),(w,.30,h),"ivory",g,r=.037)
        box((x,y,.48+h),(w*1.12,.35,.14),"slate",g,r=.035).rotation_euler.x=.1


def reed_batch(points,g,ripe=False):
    verts=[]; faces=[]; colors=[]
    names=("grove","leaf","tip","straw","husk","gold")

    def blade(a,b,c,width,color):
        first=len(verts)
        q=Vector((c.y-a.y,a.x-c.x,0)).normalized()*width
        verts.extend((a-q*.35,a+q*.35,b+q,b-q,c,b+Vector((0,0,width*.32))))
        faces.extend(tuple(first+i for i in poly) for poly in ((0,5,3),(0,1,5),(1,2,5),(3,5,4),(5,2,4)))
        colors.extend((color,)*5)

    def kernel(x,y,z,s,color):
        first=len(verts)
        for dx,dy,dz in ((0,0,-1),(-.44,0,0),(0,-.44,0),(.44,0,0),(0,.44,0),(0,0,1)):
            verts.append((x+dx*s,y+dy*s,z+dz*s))
        faces.extend(tuple(first+i for i in poly) for poly in ((0,2,1),(0,3,2),(0,4,3),(0,1,4),(5,1,2),(5,2,3),(5,3,4),(5,4,1)))
        colors.extend((color,)*8)

    for x,y,z,h,a in points:
        base=Vector((x,y,z))
        for j in range(4):
            theta=a+j*TAU/4
            length=h*(.58+j*.1)
            span=Vector((math.cos(theta),math.sin(theta),0))*h*(.15+j*.05)
            blade(base,base+span*.40+Vector((0,0,length*.68)),base+span+Vector((0,0,length)),h*.031,(2,5,3,5)[j] if ripe else j%3)
        if not ripe:
            continue
        for j in range(2):
            theta=a+j*2.46
            reach=Vector((math.cos(theta),math.sin(theta),0))*h*.22
            crown=base+reach*.52+Vector((0,0,h*.99))
            tip=base+reach+Vector((0,0,h*.80))
            blade(base,crown,tip,h*.015,5)
            for row in range(3):
                p=crown.lerp(tip,(row+1)/4)
                for sgn in (-1,1):
                    kernel(p.x+sgn*h*.036,p.y+sgn*h*.036,p.z-h*.032,h*.036,3+(row+j)%2)
    if not verts:
        return
    shape=bpy.data.meshes.new("clay rice rows")
    shape.from_pydata(verts,[],faces); shape.update()
    for name in names:
        shape.materials.append(mat(name))
    for f,color in zip(shape.polygons,colors):
        f.material_index=color
        f.use_smooth=True
    o=bpy.data.objects.new("clay rice rows",shape)
    scene.collection.objects.link(o)
    o.parent=g
    return o


def paddy_rows(g,x0,x1,y0,y1,z,spacing=.29,height=.45,ripe=False,seed=827):
    """Batch visible seedlings and rice heads into one object per patch."""
    randomizer=random.Random(seed)
    points=[]
    for row in range(max(0,round((y1-y0)/spacing))):
        for col in range(max(0,round((x1-x0)/spacing))):
            points.append((
                x0+(col+.5)*spacing+randomizer.uniform(-.056,.056),
                y0+(row+.5)*spacing+randomizer.uniform(-.046,.046),
                z, height*randomizer.uniform(.82,1.14), randomizer.random()*TAU,
            ))
    return reed_batch(points,g,ripe)
