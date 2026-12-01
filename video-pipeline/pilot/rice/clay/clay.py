import bpy
import math
import random
from mathutils import Vector

TAU = math.tau
scene = bpy.context.scene
shape_cache = {}
materials = {}
rng = random.Random(534)
F = bpy.data.fonts.load(str(__import__("pathlib").Path(__file__).with_name("GowunDodum-Regular.ttf")))

P = {
    "paper":"eddbc0","cream":"f4e6cd","rice":"f5ecdc","ivory":"ead9b9","sand":"c8a16d",
    "grove":"526934","leaf":"6b883a","tip":"a2aa44","grass":"8b8146","olive":"425635",
    "gold":"d1993e","ochre":"aa642c","straw":"e5b453","husk":"bd8645","bran":"a5784c",
    "soil":"775236","edge":"ab8455","wood":"ab7551","lightwood":"c5946e","brown":"584335",
    "ink":"3e3333","hair":"343033","skin":"d7a386","blush":"b96958","heel":"4b5352",
    "sage":"889c87","oliveblue":"6f8e79","teal":"477d71","water":"82aea0","ripple":"b9d1b7",
    "deep":"4b726a","jade":"599785","citron":"e8cf82","cloth":"cf8e68","rust":"bf6450",
    "red":"ab3829","slate":"476374","night":"404f52","steel":"a8b4ae","tire":"343732",
    "window":"a4c7c0","shadowglas":"67918e","clear":"c7dbc8","coffee":"6c4736",
    "ridge":"718b8a","distantridge":"879eaa","earth":"927653","tile":"e0d2b4",
}

def linear(a):
    return a/12.92 if a < .04045 else ((a+.055)/1.055)**2.4

def mat(name, alpha=1):
    key = (name, alpha)
    if key in materials:
        return materials[key]
    code = P.get(name, name)
    c = tuple(linear(int(code[i:i+2],16)/255) for i in (0,2,4))
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*c, alpha)
    m.use_nodes = True
    nodes=m.node_tree.nodes; links=m.node_tree.links
    p = nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = (*c, 1)
    p.inputs["Roughness"].default_value = .82
    p.inputs["Specular"].default_value = .24
    if alpha==1 and name not in {"water","ripple","window","shadowglas","clear","ink","hair"}:
        coord=nodes.new("ShaderNodeTexCoord")
        variation=nodes.new("ShaderNodeTexNoise")
        variation.inputs["Scale"].default_value=8 if name=="paper" else 15
        variation.inputs["Detail"].default_value=2
        links.new(coord.outputs["Object"],variation.inputs["Vector"])
        shades=nodes.new("ShaderNodeValToRGB")
        shades.color_ramp.elements[0].color=(*(v*.83 for v in c),1)
        shades.color_ramp.elements[1].color=(*(min(1,v*1.045) for v in c),1)
        links.new(variation.outputs["Fac"],shades.inputs[0])
        links.new(shades.outputs["Color"],p.inputs["Base Color"])
        bump=nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value=.11 if name in {"paper","rice","skin"} else .15
        bump.inputs["Distance"].default_value=.014
        links.new(variation.outputs["Fac"],bump.inputs["Height"])
        links.new(bump.outputs["Normal"],p.inputs["Normal"])
    if alpha < 1:
        p.inputs["Alpha"].default_value = alpha
        m.blend_method = "BLEND"
        m.shadow_method = "NONE"
    materials[key] = m
    return m

def mesh(key, verts, faces, smooth=True):
    m = bpy.data.meshes.new(str(key))
    m.from_pydata(verts, [], faces)
    m.update()
    if smooth:
        for p in m.polygons:
            p.use_smooth = True
    m.materials.append(mat("paper"))
    return m

def put(data, pos, color, parent=None):
    o = bpy.data.objects.new(str(color),data)
    scene.collection.objects.link(o)
    o.parent = parent
    o.location = pos
    if data and len(data.materials):
        slot = o.material_slots[0]
        slot.link = "OBJECT"
        slot.material = color if isinstance(color,bpy.types.Material) else mat(color)
    return o

def grp(pos=(0,0,0), parent=None):
    return put(None,pos,"rig",parent)

def box(pos, size, color, parent=None, r=.075):
    size = tuple(round(float(x),4) for x in size)
    r = round(min(r, min(size)*.48),4)
    key = ("softbox",size,r)
    if key not in shape_cache:
        half = [s/2 for s in size]
        grid = [[-h,-h+.17*r,-h+.52*r,-h+r,h-r,h-.52*r,h-.17*r,h] for h in half]
        inner = [h-r for h in half]
        verts, faces, known = [], [], {}
        for axis in range(3):
            aa,bb=(axis+1)%3,(axis+2)%3
            for sign in (-1,1):
                idx = {}
                for i,u in enumerate(grid[aa]):
                    for j,v in enumerate(grid[bb]):
                        point=[0.,0.,0.]
                        point[axis],point[aa],point[bb]=half[axis]*sign,u,v
                        base=[min(x,max(-x,y)) for x,y in zip(inner,point)]
                        n=Vector(point)-Vector(base)
                        xyz=tuple(round(x,6) for x in (Vector(base)+n.normalized()*r))
                        if xyz not in known:
                            known[xyz]=len(verts); verts.append(xyz)
                        idx[i,j]=known[xyz]
                for i in range(7):
                    for j in range(7):
                        face=(idx[i,j],idx[i+1,j],idx[i+1,j+1],idx[i,j+1])
                        faces.append(face if sign>0 else face[::-1])
        shape_cache[key] = mesh(key,verts,faces)
    return put(shape_cache[key],pos,color,parent)

def lathe(pos, profile, color, parent=None, n=48, key=None):
    key=key or ("lathe",tuple(profile),n)
    if key not in shape_cache:
        vs=[(r*math.cos(TAU*k/n),r*math.sin(TAU*k/n),z) for r,z in profile for k in range(n)]
        fs=[]
        for j in range(len(profile)-1):
            for k in range(n):
                h=(k+1)%n
                fs.append((n*j+k,n*j+h,n*(j+1)+h,n*(j+1)+k))
        shape_cache[key]=mesh(key,vs,fs)
    return put(shape_cache[key],pos,color,parent)

def ell(pos, sizes, color, parent=None, rot=None, detail=12):
    key=("ellipsoid",detail)
    profile=[(max(.0001, math.sin(math.pi*k/detail)), -math.cos(math.pi*k/detail)) for k in range(detail+1)]
    o=lathe(pos,profile,color,parent,n=detail*2,key=key)
    o.scale=sizes
    if rot: o.rotation_euler=rot
    return o

def roundtube(pos, radius, width, color, parent=None):
    p=[(.0001,-width/2),(radius*.87,-width/2),(radius*.97,-width*.45),
       (radius,-width*.29),(radius,width*.29),(radius*.97,width*.45),
       (radius*.87,width/2),(.0001,width/2)]
    return lathe(pos,p,color,parent,n=32)

def pipe(points, radius, color, parent=None, bezier=True):
    cu = bpy.data.curves.new("rounded stroke","CURVE")
    cu.dimensions="3D"; cu.resolution_u=6; cu.bevel_depth=radius; cu.bevel_resolution=3
    cu.use_fill_caps=True
    if bezier:
        spl=cu.splines.new("BEZIER")
        spl.bezier_points.add(len(points)-1)
        for b,x in zip(spl.bezier_points,points):
            b.co=x; b.handle_left_type="AUTO"; b.handle_right_type="AUTO"
    else:
        spl=cu.splines.new("POLY"); spl.points.add(len(points)-1)
        for b,x in zip(spl.points,points): b.co=(*x,1)
    cu.materials.append(mat(color))
    return put(cu,(0,0,0),color,parent)

def label3d(value,pos,size,color,parent=None):
    c=bpy.data.curves.new(value,"FONT"); c.body=value; c.font=F
    c.size=size; c.align_x="CENTER"; c.align_y="CENTER"; c.extrude=.002
    c.materials.append(mat(color))
    o=put(c,pos,color,parent); o.rotation_euler.x=math.pi/2
    return o

def key(o, frame, loc=None, rot=None, scale=None, linear=False):
    for path, value in (("location",loc),("rotation_euler",rot),("scale",scale)):
        if value is not None:
            setattr(o,path,value); o.keyframe_insert(data_path=path,frame=frame)
    if linear:
        for fc in o.animation_data.action.fcurves:
            for k in fc.keyframe_points: k.interpolation="LINEAR"

def visible(o, start, end=None):
    stack=[o]
    while stack:
        obj=stack.pop()
        stack.extend(obj.children)
        if start>1:
            obj.hide_render=True; obj.keyframe_insert(data_path="hide_render",frame=start-1)
        obj.hide_render=False; obj.keyframe_insert(data_path="hide_render",frame=start)
        if end is not None:
            obj.hide_render=False; obj.keyframe_insert(data_path="hide_render",frame=end-1)
            obj.hide_render=True; obj.keyframe_insert(data_path="hide_render",frame=end)

def area(name,pos,energy,size,target):
    d=bpy.data.lights.new(name,"AREA"); d.energy=energy; d.shape="DISK"; d.size=size
    o=bpy.data.objects.new(name,d); scene.collection.objects.link(o)
    o.location=pos; o.rotation_euler=(Vector(target)-o.location).to_track_quat("-Z","Y").to_euler()

def setup(fps,res,engine="BLENDER_EEVEE"):
    bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
    scene.timeline_markers.clear()
    scene.render.engine=engine
    scene.render.resolution_x=res; scene.render.resolution_y=res; scene.render.resolution_percentage=100
    scene.render.fps=fps
    scene.render.image_settings.file_format="PNG"; scene.render.image_settings.color_mode="RGB"
    scene.render.image_settings.compression=15
    scene.view_settings.view_transform="Standard"; scene.view_settings.look="None"
    scene.view_settings.exposure=-.28
    scene.world.use_nodes=True
    scene.world.node_tree.nodes.get("Background").inputs[0].default_value=(.63,.57,.52,1)
    scene.world.node_tree.nodes.get("Background").inputs[1].default_value=.55
    scene.eevee.taa_render_samples=int(__import__("os").getenv("SAMPLES","4"))
    scene.eevee.use_gtao=True; scene.eevee.gtao_distance=1.5; scene.eevee.gtao_factor=1.32
    scene.eevee.use_soft_shadows=True
    scene.eevee.shadow_cube_size="512"; scene.eevee.shadow_cascade_size="1024"
    if engine=="BLENDER_WORKBENCH":
        w=scene.display.shading; w.light="STUDIO"; w.studio_light="paint.sl"
        w.color_type="MATERIAL"; w.show_shadows=True; w.show_cavity=True; w.cavity_type="BOTH"
        w.cavity_ridge_factor=1.08; w.cavity_valley_factor=1.08
        w.curvature_ridge_factor=1.04; w.curvature_valley_factor=.6
        w.show_specular_highlight=False; scene.display.render_aa="8"
    area("Large softbox",(-3,-4,8),820,5.2,(0,0,0))
    area("Fill card",(5,-2,5),225,4.8,(0,0,0))
    area("Warm rim",(-1,6,6),470,5,(0,0,0))
    box((0,0,-.30),(200,200,.58),"paper",r=.038)

def cam(eye=(4.0,-8.8,6.5),at=(0,0,1.7),size=8.8):
    d=bpy.data.cameras.new("Photographic camera"); d.type="ORTHO"; d.ortho_scale=size
    d.clip_end=220
    o=bpy.data.objects.new("Photographic camera",d); scene.collection.objects.link(o)
    o.location=eye; o.rotation_euler=(Vector(at)-o.location).to_track_quat("-Z","Y").to_euler()
    scene.camera=o
    return o

def capsule(a,b,r,color,parent=None):
    a,b=Vector(a),Vector(b)
    o=ell((a+b)/2,(r,r,(b-a).length/2+r*.30),color,parent)
    o.rotation_euler=(b-a).to_track_quat("Z","Y").to_euler()
    return o

def grain(pos,color,parent=None,s=.10,rot=0,short=False):
    return ell(pos,(s*(.74 if short else 1),s*.38,s*.33),color,parent,(0,0,rot),detail=6)
