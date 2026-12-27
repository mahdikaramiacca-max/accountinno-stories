import bpy,sys,math,os
W=sys.argv[1]; S=int(sys.argv[2]) if len(sys.argv)>2 else 48; SC=int(sys.argv[3]) if len(sys.argv)>3 else 100
D='/home/claude/stories/tes/'
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
sc.render.engine='CYCLES'; sc.cycles.samples=S; sc.cycles.use_denoising=True; sc.cycles.max_bounces=5
sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=SC
sc.view_settings.view_transform='AgX'; wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True
def world(c,s): n=wd.node_tree.nodes['Background']; n.inputs[0].default_value=(*c,1); n.inputs[1].default_value=s
def mat(n,c,r=.6,m=0,noise=None,bump=0,scale=6):
    M=bpy.data.materials.new(n); M.use_nodes=True; t=M.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m
    if noise or bump:
        tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=noise or (1,1,1); nz=t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=scale; nz.inputs['Detail'].default_value=9
        t.links.new(tc.outputs['Object'],mp.inputs[0]); t.links.new(mp.outputs[0],nz.inputs['Vector'])
        cr=t.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.3; cr.color_ramp.elements[1].position=.72; cr.color_ramp.elements[0].color=(*[x*.55 for x in c],1); cr.color_ramp.elements[1].color=(*[min(1,x*1.35) for x in c],1)
        t.links.new(nz.outputs[0],cr.inputs[0]); t.links.new(cr.outputs[0],b.inputs['Base Color'])
        if bump: bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.02; t.links.new(nz.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal'])
    return M
def box(l,s,m,bev=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=3
    return o
def cyl(l,r,h,m,rot=(0,0,0)): bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=l,rotation=rot,vertices=48); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def cam(l,t,lens=50,ortho=None):
    bpy.ops.object.camera_add(location=l); c=bpy.context.object; sc.camera=c; c.data.lens=lens
    from mathutils import Vector
    c.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler()
    if ortho: c.data.type='ORTHO'; c.data.ortho_scale=ortho
def light(k,l,e,col,t=None,**kw):
    from mathutils import Vector
    bpy.ops.object.light_add(type=k,location=l); o=bpy.context.object; o.data.energy=e; o.data.color=col
    for a,b in kw.items(): setattr(o.data,a,b)
    if t: o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler()
# coordinates: x right, z up, wall at y=0, camera at -y. visible 2.25 x 4
if W=='wall':
    world((.3,.2,.13),.10); w=mat('w',(.16,.085,.045),.55,noise=(14,1,1),bump=.25,scale=3)
    box((0,.1,0),(6,.2,8),w)
    tr=mat('t',(.19,.10,.052),.45,noise=(10,10,1.2),bump=.15,scale=3)
    for z0,h in ((.55,2.6),(-1.42,1.0)):
        for x in (-1.75,0,1.75):
            hw,hh=.78,h/2
            for (dx,dz,sx,sz) in ((-hw,0,.05,h),(hw,0,.05,h),(0,-hh,1.6,.05),(0,hh,1.6,.05)): box((x+dx,-.02,z0+dz),(sx,.06,sz),tr,.018)
    box((0,-.03,-.86),(6,.09,.07),tr,.02); box((0,-.04,-2.0),(6,.1,.16),tr,.02)
    fl=mat('f',(.10,.045,.02),.22,noise=(1,8,1),scale=3); box((0,-2,-2.13),(6,4.3,.1),fl)
    br=mat('b',(.55,.36,.14),.28,1); cyl((0,-.03,1.72),.07,.04,br,(math.pi/2,0,0)); cyl((0,-.16,1.75),.016,.3,br,(math.pi/2,0,0)); 
    bpy.ops.mesh.primitive_cone_add(radius1=.13,radius2=.05,depth=.17,location=(0,-.31,1.70),vertices=48); o=bpy.context.object; o.data.materials.append(br); bpy.ops.object.shade_smooth()
    em=mat('e',(1,.8,.5)); n=em.node_tree.nodes['Principled BSDF']; n.inputs['Emission Color'].default_value=(1,.78,.48,1); n.inputs['Emission Strength'].default_value=26; bpy.ops.mesh.primitive_uv_sphere_add(radius=.055,location=(0,-.31,1.605)); bpy.context.object.data.materials.append(em)
    light('SPOT',(0,-.33,1.58),210,(1,.72,.42),(0,.02,-.35),spot_size=2.0,spot_blend=.9,shadow_soft_size=.05)
    light('AREA',(-3,-3,2),30,(1,.6,.35),(0,0,0),size=2)
    cam((0,-7.6,-.05),(0,0,-.05),68)
elif W=='frame':
    sc.render.film_transparent=True; sc.render.resolution_x=1050; sc.render.resolution_y=1350; world((.9,.8,.65),.5)
    im=bpy.data.images.load(D+'ledger.png'); M=bpy.data.materials.new('p'); M.use_nodes=True; t=M.node_tree; tx=t.nodes.new('ShaderNodeTexImage'); tx.image=im; b=t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.9; t.links.new(tx.outputs[0],b.inputs['Base Color'])
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,0,0),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.scale=(1.8,2.4,1); o.data.materials.append(M)
    g=mat('g',(.42,.24,.075),.36,1,noise=(3,3,3),bump=.5,scale=14); dk=mat('d',(.10,.045,.02),.5)
    for k,(off,th,dp,m) in enumerate(((.03,.07,.05,dk),(.105,.10,.13,g),(.175,.06,.08,g),(.215,.035,.17,g))):
        for sx in (-1,1): box((sx*(.9+off),-dp/2+.017,0),(th-.001,dp,2.4+2*off+th-.004),m,.018)
        for sz in (-1,1): box((0,-dp/2+.02,sz*(1.2+off)),(1.8+2*off+th,dp,th),m,.018)
    light('AREA',(-1.2,-2.2,2.8),120,(1,.86,.66),(0,0,.2),size=1.4); light('AREA',(2.4,-2.6,.2),30,(1,.8,.6),(0,0,0),size=1.5)
    cam((0,-8,0),(0,0,0),ortho=2.93)
elif W=='poles':
    sc.render.resolution_x=1200; sc.render.resolution_y=900; world((.62,.64,.68),1.0); g=mat('g',(.09,.085,.075),.95,noise=(1,1,1),bump=1,scale=2); box((0,40,-.5),(200,200,1),g)
    p=mat('p',(.05,.04,.03),.8)
    prev=None
    for i in range(9):
        x=-3.2+i*1.15; y=4+i*7
        cyl((x,y,3.6),.13,7.2,p); 
        for z in (6.7,6.1): box((x,y,z),(2.3,.13,.13),p)
        pts=[(x+a,y,z+.1) for z in (6.7,6.1) for a in (-1,-.5,.5,1)]
        if prev:
            for a,bb in zip(prev,pts):
                cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.018; sp=cu.splines.new('POLY'); sp.points.add(12)
                for j in range(13): f=j/12; sp.points[j].co=(a[0]+(bb[0]-a[0])*f,a[1]+(bb[1]-a[1])*f,a[2]+(bb[2]-a[2])*f-.55*4*f*(1-f),1)
                o=bpy.data.objects.new('c',cu); cu.materials.append(p); sc.collection.objects.link(o)
        prev=pts
    light('SUN',(0,0,9),2.2,(1,1,1),(3,-6,0),angle=.02); cam((.6,-6,1.5),(1.2,20,5.4),32)
elif W=='tower':
    sc.render.resolution_x=900; sc.render.resolution_y=1200; world((.7,.72,.76),1.1); gl=mat('gl',(.05,.06,.07),.08,.3); c=mat('c',(.32,.31,.30),.8)
    for (X,Y,w,h) in ((0,0,8,60),(-13,8,9,38),(13,5,9,46)):
        box((X,Y,h/2),(w,w,h),gl)
        for z in range(0,h,2): box((X,Y,z),(w+.3,w+.3,.55),c)
        for a in range(5): 
            q=-w/2+a*w/4; box((X+q,Y-w/2,h/2),(.35,.5,h),c); box((X-w/2,Y+q,h/2),(.5,.35,h),c); box((X+w/2,Y+q,h/2),(.5,.35,h),c)
    light('SUN',(0,0,9),3,(1,1,1),(-6,7,-5),angle=.02); cam((-4,-17,1.5),(0,0,30),24)
elif W=='white':
    world((1,1,1),.55); w=mat('w',(.74,.73,.71),.9,noise=(1,1,1),bump=.06,scale=40); box((0,.1,0),(6,.2,8),w)
    for i in range(24): box((0,-.005,-2+i*.045),(6,.03,.022),w,.006)
    light('AREA',(-2.6,-2.4,3),190,(1,.97,.92),(0,0,.2),size=1.2); cam((0,-7.6,0),(0,0,0),68)
elif W=='desk':
    world((.12,.16,.28),.12); wd_=mat('wd',(.12,.05,.02),.3,noise=(1,9,1),bump=.1,scale=3); box((0,0,-.05),(5,3,.1),wd_,.02)
    pa=mat('pa',(.72,.62,.44),.9)
    import random; random.seed(4)
    for (X,Y,n) in ((-.78,.25,26),(.80,.45,40),(.55,-.35,9)):
        for k in range(n): o=box((X+random.uniform(-.02,.02),Y+random.uniform(-.02,.02),.012+k*.022),(.62,.46,.018),pa); o.rotation_euler[2]=random.uniform(-.09,.09)
    br=mat('br',(.55,.36,.14),.25,1); gr=mat('gr',(.01,.20,.09),.12); cyl((-.12,.55,.03),.16,.05,br); cyl((-.12,.55,.42),.018,.8,br)
    o=cyl((-.12,.46,.84),.13,.62,gr,(0,math.pi/2,0)); 
    light('AREA',(-.12,.44,.72),46,(1,.74,.42),(-.12,.3,0),shape='RECTANGLE',size=.5,size_y=.12)
    im=bpy.data.images.load(D+'ledger.png'); M=bpy.data.materials.new('p'); M.use_nodes=True; t=M.node_tree; tx=t.nodes.new('ShaderNodeTexImage'); tx.image=im; b=t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.9; t.links.new(tx.outputs[0],b.inputs['Base Color'])
    bpy.ops.mesh.primitive_plane_add(size=1,location=(-.12,-.22,.006),rotation=(0,0,.10)); o=bpy.context.object; o.scale=(.66,.88,1); o.data.materials.append(M)
    bk=mat('bk',(.07,.035,.02),.7,noise=(1,1,1),scale=5); box((0,2.2,2),(8,.1,6),bk)
    blk=mat('k',(.012,.012,.014),.3); box((.28,-.02,.10),(.34,.30,.16),blk,.05); cyl((.28,-.02,.20),.10,.03,br); 
    box((.28,0,.30),(.48,.085,.07),blk,.03); [box((.28+s*.20,0,.255),(.11,.12,.09),blk,.04) for s in (-1,1)]
    light('AREA',(-3,.6,2.2),45,(.45,.6,1),(0,0,.3),size=1.2); cam((0,-3.5,2.0),(0,.28,.78),44)
    c=sc.camera.data; c.dof.use_dof=True; c.dof.focus_distance=3.6; c.dof.aperture_fstop=1.4
elif W=='shop':
    import random; random.seed(11); world((.10,.14,.22),.10)
    fl=mat('fl',(.10,.09,.085),.16); box((0,8,-.05),(12,40,.1),fl); box((0,8,3.55),(12,40,.1),mat('ce',(.05,.05,.055),.9))
    st=mat('st',(.16,.13,.11),.45,.4)
    cols=[mat('c%d'%i,c,.4) for i,c in enumerate([(.5,.04,.03),(.55,.30,.05),(.05,.16,.12),(.60,.52,.38),(.07,.11,.24),(.28,.10,.04),(.45,.42,.36)])]
    for sd in (-1,1):
        X=sd*1.75
        box((sd*2.15,8,1.4),(.06,22,2.8),st)
        for z in (.12,.68,1.24,1.80,2.36): box((X+sd*.1,8,z),(.62,22,.045),st)
        for z in (.145,.705,1.265,1.825,2.385):
            y=-1.8
            while y<18:
                c=random.choice(cols); w=random.uniform(.13,.24); h=random.uniform(.24,.46); k=random.randint(2,5); rd=random.random()<.4
                for _ in range(k):
                    if random.random()<.93:
                        if rd: cyl((X-sd*.02,y+w/2,z+h*.35),w*.46,h*.7,c)
                        else: box((X-sd*.02,y+w/2,z+h/2),(.26,w*.93,h),c,.008)
                    y+=w
                y+=.03
    for y in (1.5,5.5,9.5,13.5): light('AREA',(0,y,3.45),70 if y!=5.5 else 150,(1,.72,.44),(0,y,0),shape='RECTANGLE',size=.5,size_y=1.3)
    light('AREA',(0,19,1.8),160,(.45,.62,1),(0,0,1),size=2.4)
    cam((0,-4.6,1.35),(0,8,1.62),30)
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA' if W=='frame' else 'RGB'
sc.render.filepath=D+W+'.png'; bpy.ops.render.render(write_still=True)
