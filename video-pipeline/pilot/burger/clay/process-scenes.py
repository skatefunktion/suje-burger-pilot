"""Source-timed process miniatures, assembled from fixed sets and intact parts.

No contour flow, correspondence field, image morph or frame cross-fade. Moving
parts translate/rotate as whole objects. Uniform sizing represents actual flower
growth and dough rising; it never changes an object's aspect ratio.
"""
from functools import lru_cache
from pathlib import Path
import json

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE=Path(__file__).resolve().parent
SIDE=1080
R=None


def configure(rigid, frames=None):
    global R
    R=rigid


@lru_cache(maxsize=24)
def plate(name):
    value=cv2.imread(str(HERE/'reference-assets'/name))
    assert value is not None, name
    return cv2.resize(value,(SIDE,SIDE),interpolation=cv2.INTER_CUBIC)


def cropped(rgb, alpha, position=(0,0), width=None):
    x,y,w,h=cv2.boundingRect(np.uint8(alpha>=32))
    assert w and h, 'Empty authored sprite'
    rgb=rgb[y:y+h,x:x+w];alpha=alpha[y:y+h,x:x+w]
    if width is not None:
        size=(width,max(1,round(h*width/w)))
        rgb=cv2.resize(rgb,size,interpolation=cv2.INTER_CUBIC)
        alpha=cv2.resize(alpha,size,interpolation=cv2.INTER_CUBIC)
    return rgb,alpha,position


@lru_cache(maxsize=50)
def part(name,index=0,cols=2,rows=2,width=150):
    sheet=cv2.imread(str(HERE/'reference-assets'/name),cv2.IMREAD_UNCHANGED)
    assert sheet is not None and sheet.shape[2]==4, name
    h,w=sheet.shape[:2];row,col=divmod(index,cols)
    cell=sheet[row*h//rows:(row+1)*h//rows,col*w//cols:(col+1)*w//cols]
    alpha=cell[:,:,3]
    if name.startswith('drive-in-') and name.endswith('actors.webp'):
        # Ignore faint atlas-divider lines: they are not part of a car/person.
        _,labels,stats,_=cv2.connectedComponentsWithStats(np.uint8(alpha>=32))
        label=1+np.argmax(stats[1:,cv2.CC_STAT_AREA])
        alpha=np.where(labels==label,alpha,0).astype(np.uint8)
    return cropped(cell[:,:,:3],alpha,width=width)


def similarity(sprite, scale=1, angle=0):
    """A similarity pose preserves all lengths' ratios: no anisotropic stretch."""
    rgb,alpha,position=sprite
    rgba=Image.fromarray(np.dstack((rgb,alpha)))
    if scale!=1:
        rgba=rgba.resize((max(1,round(rgba.width*scale)),
            max(1,round(rgba.height*scale))),Image.Resampling.BICUBIC)
    if angle:
        rgba=rgba.rotate(float(angle),resample=Image.Resampling.BICUBIC,expand=True)
    result=np.array(rgba)
    return result[:,:,:3],result[:,:,3],position


def ease(value):
    t=float(np.clip(value,0,1))
    return t*t*(3-2*t)


def path(frame, keys):
    return tuple(np.interp(frame,[k[0] for k in keys],[k[i] for k in keys])
        for i in (1,2))


@lru_cache(maxsize=24)
def cutout(key,rect):
    pic=R.image(key);x0,y0,x1,y1=rect
    cell=pic[y0:y1,x0:x1]
    hsv=cv2.cvtColor(cell,cv2.COLOR_BGR2HSV)
    mask=np.uint8((hsv[:,:,1]>58)|(hsv[:,:,2]<204))*255
    mask=cv2.morphologyEx(mask,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    solid=np.zeros_like(mask)
    for contour in cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0]:
        if cv2.contourArea(contour)>20:cv2.drawContours(solid,[contour],-1,255,-1)
    x,y,w,h=cv2.boundingRect(solid)
    return cropped(cell,solid,(x0+x+w/2,y0+y+h/2))


def dairy(frame):
    canvas=R.paper_plate(440).copy()
    for start,rect in zip((384,398,414,428),
            ((35,250,525,618),(540,250,1055,625),
             (35,630,525,1020),(540,630,1060,1020))):
        if frame<start:continue
        x0,y0,x1,y1=rect
        cell=R.image(440)[y0:y1,x0:x1]
        # White cow legs and pale milk are part of the sculpt, not a chroma key.
        alpha=np.full(cell.shape[:2],255,np.uint8)
        alpha[:4]=0;alpha[-4:]=0;alpha[:,:4]=0;alpha[:,-4:]=0
        alpha=cv2.GaussianBlur(alpha,(9,9),2)
        sprite=cell,alpha,(0,0);x,y=(x0+x1)/2,(y0+y1)/2
        R.place(canvas,sprite,(x,y+65*(1-ease((frame-start)/8))))
    return canvas


def garden(frame):
    canvas=plate('flower-empty.webp').copy()
    if frame<530:
        flower=part('garden-actors.webp',0,width=310)
        bloom=.32+.68*ease((frame-448)/25)
        R.place(canvas,similarity(flower,bloom),(655,637))
    else:
        fruit=part('garden-actors.webp',1,width=320)
        growth=.4+.6*ease((frame-530)/14)
        R.place(canvas,similarity(fruit,growth),(606,649))
    if 463<=frame<529:
        bee=part('garden-actors.webp',2,width=115)
        x,y=path(frame,[(463,1120,400),(476,620,675),(504,650,582),
            (516,820,430),(529,1160,140)])
        R.place(canvas,similarity(bee,angle=4*np.sin(frame*.3)),
            (x+7*np.sin(frame*.8),y+4*np.cos(frame*.7)))
    if frame>=550:
        pickles=part('garden-actors.webp',3,width=252)
        R.place(canvas,pickles,(900,368+45*(1-ease((frame-550)/8))))
        cv2.arrowedLine(canvas,(735,590),(820,424),(71,100,170),3,cv2.LINE_AA,tipLength=.07)
        for i in range(5):
            cx,cy=548+i*30,590+i*30
            cv2.line(canvas,(cx-37,cy+37),(cx+37,cy-37),(169,142,110),2,cv2.LINE_AA)
    if frame>=558:
        jar=cutout(568,(805,495,1000,737));x,y=jar[2]
        R.place(canvas,jar,(x,y+55*(1-ease((frame-558)/8))))
        cv2.arrowedLine(canvas,(907,487),(907,527),(71,100,170),3,cv2.LINE_AA,tipLength=.2)
    return canvas


def harvest_truck_position(frame):
    # In the source, truck wheels sit ~100px below the combine's, not 250px.
    # Keep the clay bed directly below the pipe while the truck waits.
    return path(frame,[(576,1210,708),(595,690,708),(639,690,708)])


GRAIN_START=595
FLOUR_ENTRY_START=576
FLOUR_SETTLED=588


def grain_particles(frame):
    """Emit at the pipe AFTER parking; never prefill a falling stream."""
    particles=[]
    for i in range(44):
        age=frame-(GRAIN_START+i//2)
        if 0<=age<18:
            particles.append((778+5*np.sin(i*3.1),318+390*(age/18)**2))
    return particles


@lru_cache(maxsize=1)
def flour_miniature():
    # Retain the source's milling explanation, not the pasted white photo card.
    # Isolate the existing intact clay mill and sack, removing the panel border.
    cell=R.image(632)[835:1060,856:1060].copy()
    hsv=cv2.cvtColor(cell,cv2.COLOR_BGR2HSV)
    alpha=np.uint8((hsv[:,:,2]<195)|((hsv[:,:,0]<28)&(hsv[:,:,1]>78)))*255
    # The original inset's lower/right rules are not part of the miniature.
    alpha[217:]=0;alpha[:,178:]=0
    alpha[:4]=0;alpha[-4:]=0;alpha[:,:4]=0;alpha[:,-4:]=0
    solid=np.zeros_like(alpha)
    for contour in cv2.findContours(alpha,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0]:
        if cv2.contourArea(contour)>70:cv2.drawContours(solid,[contour],-1,255,-1)
    # Typeset on the actual sack BEFORE the intact miniature moves/scales.
    # A screen-space label used to sit on its right edge and type only "밀".
    image=Image.fromarray(cv2.cvtColor(cell,cv2.COLOR_BGR2RGB))
    draw=ImageDraw.Draw(image)
    face=ImageFont.truetype(str(HERE/'fonts'/'GowunDodum-Regular.ttf'),32)
    box=face.getbbox('밀가루')
    center=(80,164)
    draw.text((center[0]-(box[0]+box[2])/2,center[1]-(box[1]+box[3])/2),
        '밀가루',font=face,fill=(82,57,32))
    cell=cv2.cvtColor(np.asarray(image),cv2.COLOR_RGB2BGR)
    return cropped(cell,cv2.GaussianBlur(solid,(3,3),.4),width=220)


def flour_position(frame):
    # Introduce the explanation alongside harvesting, not in its final second.
    # Full-size and stationary for 52 frames (2.17s) before the next shot.
    return 952,916+380*(1-ease((frame-FLOUR_ENTRY_START)/(FLOUR_SETTLED-FLOUR_ENTRY_START)))


def harvest(frame):
    canvas=plate('harvest-empty.webp').copy()
    truck=part('truck-korea-actor.webp',0,1,1,360)
    # The source grain truck arrives facing left and waits under the pipe;
    # it neither backs in nose-first to the right nor reverses away afterward.
    rgb,alpha,origin=truck
    truck=rgb[:,::-1],alpha[:,::-1],origin
    x,y=harvest_truck_position(frame)
    for xx,yy in grain_particles(frame):
        cv2.ellipse(canvas,(round(xx),round(yy)),(3,5),12,0,360,(48,146,211),-1,cv2.LINE_AA)
    R.place(canvas,truck,(x,y))
    if frame>=FLOUR_ENTRY_START:
        R.place(canvas,flour_miniature(),flour_position(frame))
        if frame>=615:
            cv2.arrowedLine(canvas,(852,806),(912,850),(71,100,170),3,cv2.LINE_AA,tipLength=.15)
    return canvas


GRINDER_OUTLET=(486,626)
PORTION_STARTS=(640,650,660,670)
BALL_FORM=(522,670)
BALL_LANDING=(522,825)  # 58px round portion rests on the belt at y=854.


def grinder_flow(canvas,frame):
    """Feed a forming portion, then cut the strands before that portion falls."""
    forming=next((item for item in press_items(frame) if item[0]=='forming'),None)
    if forming is None:return
    _,_,center,age=forming
    radius=29*(.25+.75*ease(age/4))
    rgb,alpha,_=part('grinder-actors.webp',0,width=58)
    red=(alpha>200)&(rgb[:,:,2]>rgb[:,:,1]*1.5)
    colour=np.median(rgb[red],axis=0)
    for i in range(6):
        start=np.array(GRINDER_OUTLET)+np.array((-6,(i-2.5)*2))
        end=np.array(center)+np.array(((i-2.5)*3,-radius*.65))
        control=np.array((end[0],GRINDER_OUTLET[1]+i))
        t=np.linspace(0,1,30)[:,None]
        curve=np.int32((1-t)**2*start+2*(1-t)*t*control+t*t*end)
        for multiplier,width in ((.7,6),(1,4),(1.12,1)):
            ink=tuple(int(v) for v in np.minimum(255,colour*multiplier))
            cv2.polylines(canvas,[curve],False,ink,width,cv2.LINE_AA)


def press_items(frame):
    """One continuous portion: extrude, detach, fall, belt, press, stack."""
    items=[]
    for index,start in enumerate(PORTION_STARTS):
        age=frame-start
        if age<0:continue
        if age<=4:
            items.append(('forming',index,BALL_FORM,age))
        elif age<9:
            u=(age-4)/5
            items.append(('falling',index,(BALL_FORM[0],
                BALL_FORM[1]+(BALL_LANDING[1]-BALL_FORM[1])*u*u),age))
        elif age<22:
            # Constant belt velocity starts only AFTER contact with its surface.
            x=BALL_LANDING[0]+(815-BALL_LANDING[0])*(age-9)/13
            items.append(('ball',index,(x,BALL_LANDING[1]),age))
        elif age<26:
            # The die occludes the instantaneous sculpt swap at full pressure.
            items.append(('flat',index,(815,831),age))
        elif age<32:
            # Carry the pressed disc onto the receiving stack. Finish above
            # its landing spot before lowering it; never ghost through a disc.
            u=ease((age-26)/6)
            items.append(('flat',index,(815+(974-815)*u,
                831+(41-index*16)*u-18*np.sin(np.pi*u)),age))
        else:
            items.append(('stack',index,(974,872-index*16),age))
    return items


@lru_cache(maxsize=1)
def opaque_patty():
    """Remove the translucent cast-shadow halo before drawing layered food."""
    rgb,alpha,origin=part('grinder-actors.webp',1,width=90)
    # The meat's original matte is 252/255, including its interior. Repeated
    # semitransparent discs made the rims show through the next patty.
    contours=cv2.findContours(np.uint8(alpha>150),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0]
    alpha=np.zeros_like(alpha)
    cv2.drawContours(alpha,[max(contours,key=cv2.contourArea)],-1,255,
        cv2.FILLED,lineType=cv2.LINE_AA)
    return rgb,alpha,origin


def grinder(frame):
    canvas=plate('grinder-empty.webp').copy()
    grinder_flow(canvas,frame)
    ball=part('grinder-actors.webp',0,width=58)
    flat=opaque_patty()
    for kind,index,center,age in press_items(frame):
        if kind in ('forming','falling','ball'):
            scale=.25+.75*ease(age/4) if kind=='forming' else 1
            # A round clump grows at the outlet, then moves intact under gravity.
            # It does not appear from nowhere halfway along the conveyor.
            R.place(canvas,similarity(ball,scale=scale),center)
        else:
            if kind=='stack':
                # Real, opaque separator sheets distinguish the source's
                # finished stack from several copies blended into one image.
                cx,cy=center
                paper=np.int32([(cx-47,cy+18),(cx+44,cy+18),(cx+48,cy+27),(cx-50,cy+27)])
                cv2.fillConvexPoly(canvas,paper,(209,223,231),cv2.LINE_AA)
                cv2.polylines(canvas,[paper],True,(170,189,200),1,cv2.LINE_AA)
            R.place(canvas,flat,center)
    # The moving cylinder/foot is independent of the fixed support beam.
    # Full contact coincides with each portion's ball-to-patty handoff.
    depth=max(max(0,1-abs(frame-(start+22))/2) for start in PORTION_STARTS)
    yy=716+93*depth
    cv2.line(canvas,(815,430),(815,round(yy-15)),(125,132,134),7,cv2.LINE_AA)
    cv2.line(canvas,(813,430),(813,round(yy-15)),(193,201,203),2,cv2.LINE_AA)
    whole=part('grinder-actors.webp',3,width=110)
    rgb,alpha,_=whole;h=alpha.shape[0]
    foot=rgb[round(h*.75):],alpha[round(h*.75):],(0,0)
    R.place(canvas,foot,(815,yy))
    return canvas


@lru_cache(maxsize=1)
def workers():
    rgba=cv2.imread(str(HERE/'reference-assets'/'harvest-korea-worker-actors.webp'),-1)
    rgba=cv2.resize(rgba,(SIDE,SIDE),interpolation=cv2.INTER_CUBIC)
    _,labels,stats,_=cv2.connectedComponentsWithStats(np.uint8(rgba[:,:,3]>=32))
    out=[]
    for label in sorted(range(1,len(stats)),key=lambda i:stats[i,0]):
        x,y,w,h,area=stats[label]
        if area<500:continue
        mask=np.where(labels[y:y+h,x:x+w]==label,rgba[y:y+h,x:x+w,3],0)
        out.append((rgba[y:y+h,x:x+w,:3],mask,(x+w/2,y+h)))
    assert len(out)==7
    return out


def feet_pose(sprite, angle):
    rgb,alpha,_=sprite;h,w=alpha.shape
    side=2*max(h,w)+8
    rgba=Image.new('RGBA',(side,side))
    rgba.paste(Image.fromarray(np.dstack((rgb,alpha))),
        (round(side/2-w/2),round(side/2-h)))
    posed=np.array(rgba.rotate(float(angle),resample=Image.Resampling.BICUBIC))
    return posed[:,:,:3],posed[:,:,3],(0,0)


@lru_cache(maxsize=20)
def harvest_piece(row,col,component=0,height=100):
    sheet=cv2.imread(str(HERE/'reference-assets'/'harvest-puppet-parts.webp'),-1)
    h,w=sheet.shape[:2]
    cell=sheet[row*h//2:(row+1)*h//2,col*w//4:(col+1)*w//4]
    _,labels,stats,_=cv2.connectedComponentsWithStats(np.uint8(cell[:,:,3]>=32))
    ids=sorted((i for i in range(1,len(stats)) if stats[i,4]>500),key=lambda i:stats[i,1])
    label=ids[component]
    rgb,alpha,_=cropped(cell[:,:,:3],np.where(labels==label,cell[:,:,3],0).astype(np.uint8))
    size=(round(rgb.shape[1]*height/rgb.shape[0]),height)
    return cv2.resize(rgb,size,interpolation=cv2.INTER_CUBIC),\
        cv2.resize(alpha,size,interpolation=cv2.INTER_LINEAR),(0,0)


def rotate_point(point,pivot,angle):
    dx,dy=np.subtract(point,pivot);a=np.deg2rad(angle)
    return np.array((np.cos(a)*dx+np.sin(a)*dy,-np.sin(a)*dx+np.cos(a)*dy))


@lru_cache(maxsize=1)
def harvest_landmarks():
    return json.loads((HERE/'reference-assets'/'harvest-landmarks.json').read_text())


@lru_cache(maxsize=2)
def harvest_atlas(index):
    value=cv2.imread(str(HERE/'reference-assets'/f'harvest-full-poses-{index}.webp'),-1)
    assert value is not None and value.shape==(3200,3200,4)
    return value


def harvest_action(frame,index):
    t=int(np.clip(frame-704,0,63))
    data=harvest_landmarks()[f'{index}-{t:02d}']
    # Source foreground adults are about 270px tall when upright. The lettuce
    # worker stands below/in front of the conveyor, never with hips on its rail.
    foot=np.array(((650,905),(920,995))[index],dtype=float)
    # The tomato picker faces the vine at screen-right, not the lettuce field.
    direction=(-1,1)[index]
    def position(point):
        return foot+np.array(((point[0]-data['feet'][0])*direction,
            point[1]-data['feet'][1]))
    return data,foot,position(data['crop']),foot+(direction*60,-16)


def harvest_worker(frame,index):
    t=int(np.clip(frame-704,0,63));row,col=divmod(t,8)
    cell=harvest_atlas(index)[row*400:(row+1)*400,col*400:(col+1)*400]
    data,foot,_,_=harvest_action(frame,index)
    fx,fy=data['feet']
    if index==0:
        cell=cell[:,::-1];fx=399-fx
    return (cell[:,:,:3],cell[:,:,3],(0,0)),foot+(200-fx,200-fy)


def picking(frame):
    canvas=plate('hand-harvest-empty.webp').copy()
    shadow=canvas.copy()
    for index in (0,1):
        _,foot,_,basket=harvest_action(frame,index)
        for center,axes in ((foot+(0,7),(28,5)),(basket+(0,23),(37,5))):
            cv2.ellipse(shadow,tuple(np.rint(center).astype(int)),axes,0,0,360,
                (45,66,54),-1,cv2.LINE_AA)
    canvas=cv2.addWeighted(canvas,.79,shadow,.21,0)
    for index in (0,1):
        data,foot,crop_position,basket_position=harvest_action(frame,index)
        crop=harvest_piece(index,3,0,30)
        if frame<728:
            # Low lettuce grows on the ground; tomatoes already grow on vines.
            if index==0:
                _,_,pick_position,_=harvest_action(722,index)
                R.place(canvas,crop,pick_position)
        elif data['holding']:
            R.place(canvas,crop,crop_position)
        # A single complete rendered body, including continuous sleeves/waist.
        worker,center=harvest_worker(frame,index)
        R.place(canvas,worker,center)
        if data['deposited']:
            R.place(canvas,crop,basket_position+(0,-20))
        basket=harvest_piece(index,3,1,45)
        R.place(canvas,basket,basket_position)
    return canvas


@lru_cache(maxsize=1)
def door_bounds():
    pic=plate('bakery-empty.webp');hsv=cv2.cvtColor(pic,cv2.COLOR_BGR2HSV)
    mask=np.uint8((hsv[:,:,0]>9)&(hsv[:,:,0]<30)&
        (hsv[:,:,1]>90)&(hsv[:,:,2]>70))*255
    mask[:480]=0;mask[:,:570]=0;mask[850:]=0
    cs=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0]
    return cv2.boundingRect(max(cs,key=cv2.contourArea))


def bakery(frame):
    canvas=plate('bakery-empty.webp').copy()
    x,y,w,h=door_bounds()
    opening=ease((frame-784)/6)*(1-ease((frame-807)/7))
    if opening:
        cv2.rectangle(canvas,(x,y),(x+w,y+h),(27,26,33),-1)
        door=plate('bakery-empty.webp')[y:y+h,x:x+w]
        R.place(canvas,(door,np.full((h,w),255,np.uint8),(0,0)),
            (x+w/2,y+h/2+opening*560))
    shift=550*ease((frame-790)/9)*(1-ease((frame-807)/9))
    tray=np.array([(45,687),(505,687),(530,817),(22,817)],np.int32)
    tray+=np.array([round(shift),round(-shift*.11)])
    cv2.fillConvexPoly(canvas,tray,(102,113,123),cv2.LINE_AA)
    cv2.polylines(canvas,[tray],True,(173,181,185),5,cv2.LINE_AA)
    for row in range(3):
        for col in range(4):
            bun=R.burger_part(0,92)
            rgb,alpha,_=bun
            baked=ease((frame-799)/10)
            pale=np.clip(rgb.astype(float)*.45+np.array([151,164,166]),0,255)
            material=np.uint8(pale*(1-baked)+rgb*baked)
            rise=.72+.28*ease((frame-768)/19)
            R.place(canvas,similarity((material,alpha,(0,0)),rise),
                (97+col*111+shift,708+row*37-shift*.11))
    # Coordinates are on the resized 1080 plate: the previous x=256 was a
    # detached pivot, left of the physical clock's center at (301,338).
    center=CLOCK_CENTER
    minutes=210+75*(frame-768)/63  # 03:30 to 04:45, minute:hour rate 12:1.
    for length,angle,width in [(44,minutes*np.pi/30,3),(30,minutes*np.pi/360,4)]:
        end=(round(center[0]+length*np.sin(angle)),round(center[1]-length*np.cos(angle)))
        cv2.line(canvas,center,end,(57,58,64),width,cv2.LINE_AA)
    cv2.circle(canvas,center,5,(57,58,64),-1,cv2.LINE_AA)
    return canvas


CLOCK_CENTER=(301,338)


@lru_cache(maxsize=12)
def slice_piece(index,piece=0,width=140):
    sheet=cv2.imread(str(HERE/'reference-assets'/'slicing-actors.webp'),-1)
    h,w=sheet.shape[:2];row,col=divmod(index,2)
    cell=sheet[row*h//3:(row+1)*h//3,col*w//2:(col+1)*w//2]
    _,labels,stats,_=cv2.connectedComponentsWithStats(np.uint8(cell[:,:,3]>=32))
    ids=sorted([i for i in range(1,len(stats)) if stats[i,4]>500],key=lambda i:stats[i,0])
    label=ids[piece]
    return cropped(cell[:,:,:3],np.where(labels==label,cell[:,:,3],0).astype(np.uint8),width=width)


def slicing(frame):
    canvas=plate('slicing-empty.webp').copy()
    for i,sign in enumerate((-1,1)):
        gap=38*ease((frame-1030)/10)
        R.place(canvas,slice_piece(0,i,78),(300+sign*(39+gap),513))
        gap=24*ease((frame-1050)/11)
        R.place(canvas,slice_piece(2,i,74),(590+sign*(37+gap),513))
    R.place(canvas,slice_piece(4,0,225),(836,513))
    for i in range(4):
        start=1038+i*3
        if frame>=start:
            R.place(canvas,slice_piece(1,0,155),(240+i*88,
                715+i*10-140*(1-ease((frame-start)/8))))
    if frame>=1061:
        R.place(canvas,slice_piece(3,0,151),(662,726-120*(1-ease((frame-1061)/8))))
    for i,start in enumerate((1070,1077)):
        if frame>=start:
            R.place(canvas,slice_piece(5,i,147),(800+i*100,
                750+i*45-120*(1-ease((frame-start)/8))))
    if frame<1041:
        for i in range(3):
            xx=278+i*20
            cv2.line(canvas,(xx,425),(xx,600),(164,147,116),2,cv2.LINE_AA)
    elif frame<1062:
        for i in range(3):
            xx=567+i*20
            cv2.line(canvas,(xx,425),(xx,600),(164,147,116),2,cv2.LINE_AA)
    return canvas


def drive_in(frame):
    """Drive-through: employee behind the pickup sill, never in the lane."""
    canvas=drive_through_counter()
    teal=part('drive-in-korea-actors.webp',0,width=560)
    red=part('drive-in-korea-actors.webp',1,width=560)
    exit=ease((frame-1311)/13)
    R.place(canvas,teal,(665-exit*1200,955-teal[1].shape[0]/2))
    enter=ease((frame-1320)/13)
    R.place(canvas,red,(1600-enter*935,955-red[1].shape[0]/2))
    return canvas


def drive_through_counter():
    """Occlude a complete employee sculpt with the actual window opening."""
    canvas=plate('drive-through-korea-empty.webp').copy()
    worker=canvas.copy()
    server=part('drive-in-korea-actors.webp',2,width=100)
    R.place(worker,server,(611,605+server[1].shape[0]/2))
    # The counter and jambs are in front of the person; no sliced body or legs
    # can appear on the road, including while cars uncover the service window.
    canvas[608:727,554:706]=worker[608:727,554:706]
    return canvas


def pivot_pose(sprite,pivot,angle):
    rgb,alpha,_=sprite;h,w=alpha.shape
    side=2*int(np.ceil(np.hypot(w,h)))+8
    rgba=Image.new('RGBA',(side,side))
    rgba.paste(Image.fromarray(np.dstack((rgb,alpha))),
        (round(side/2-pivot[0]),round(side/2-pivot[1])))
    posed=np.array(rgba.rotate(float(angle),resample=Image.Resampling.BICUBIC))
    return posed[:,:,:3],posed[:,:,3],(0,0)


def cow(canvas,sprite,position,frame):
    # This sculpt has no separately authored neck joint. Never cut a rectangle
    # out of it and rotate the head: that exposes a hole through the shoulder.
    R.place(canvas,sprite,position)
    rgb,alpha,_=sprite;h,w=alpha.shape
    blink=max(0,1-abs(frame%71-59)/3)
    if not blink:return
    yy,xx=np.indices(alpha.shape)
    pupils=np.uint8((rgb.max(axis=2)<75)&(alpha>220)&(xx>w*.7)&(yy<h*.87))
    count,labels,stats,centers=cv2.connectedComponentsWithStats(pupils)
    if count<2:return
    label=1+np.argmax(stats[1:,cv2.CC_STAT_AREA])
    ex,ey=centers[label];ew,eh=stats[label,2:4]
    if not .35<ew/max(eh,1)<2.5:return
    colour=tuple(int(v) for v in rgb[max(0,round(ey)-eh-2),round(ex)])
    center=(round(position[0]-w/2+ex),round(position[1]-h/2+ey))
    cv2.ellipse(canvas,center,(max(1,round(ew/2)),max(1,round(eh/2*blink))),
        0,0,360,colour,-1,cv2.LINE_AA)


def grounded_cow(canvas,sprite,x,ground_y,frame):
    cow(canvas,sprite,(x,ground_y-sprite[1].shape[0]/2),frame)


def pasture(frame):
    canvas=plate('pasture-empty.webp').copy()
    if frame<256:
        mother=part('mother-cow-actor.webp',0,1,1,570)
        cow(canvas,mother,(357,690),frame)
        pose=min(7,max(0,(frame-160)//3))
        calf=part('calf-rise-poses.webp',pose,4,2,210)
        R.place(canvas,calf,(733,871-calf[1].shape[0]/2))
    else:
        adult=part('grazing-cow-actor.webp',0,1,1,620)
        # This is the grown-animal shot, not a mother nudging a newborn.
        # Keep its complete pose fixed: the old sideways slide hit the calf.
        if frame>=298:
            small=part('grazing-cow-actor.webp',0,1,1,150)
            grounded_cow(canvas,small,112,836,frame+13)
            grounded_cow(canvas,small,900,916,frame+31)
        cow(canvas,adult,(385,710),frame)
        if frame>=298:
            # Deterministic weather motion; the terrain and cow bodies stay fixed.
            for i in range(48):
                x=(i*139+frame*2)%1080;y=310+(i*67+frame*9)%610
                cv2.line(canvas,(x,y),(x-4,y+13),(197,191,170),1,cv2.LINE_AA)
    return canvas


def render(frame):
    if 128<=frame<320:return pasture(frame)
    if 384<=frame<448:return dairy(frame)
    if 448<=frame<576:return garden(frame)
    if 576<=frame<640:return harvest(frame)
    if 640<=frame<704:return grinder(frame)
    if 704<=frame<768:return picking(frame)
    if 768<=frame<832:return bakery(frame)
    if 1024<=frame<1088:return slicing(frame)
    if 1280<=frame<1344:return drive_in(frame)
    # One authored bite at its source frame; no later camera/texture jumps.
    if 1472<=frame<1536:return R.image(1480 if frame<1488 else 1496).copy()
    return None
