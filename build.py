import bpy as b, math as m, os
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=24
s.cycles.use_denoising=True
s.render.resolution_x=1280;s.render.resolution_y=1440
s.render.resolution_percentage=100
s.view_settings.look='AgX - Medium High Contrast'
s.unit_settings.scale_length=.05
def mat(name,c,metal=0,r=.35):
 a=b.data.materials.new(name);a.use_nodes=True
 p=a.node_tree.nodes.get('Principled BSDF').inputs
 p['Base Color'].default_value=(*c,1);p['Metallic'].default_value=metal;p['Roughness'].default_value=r
 return a
coat=mat('01 / Powder • Lagoon',(.045,.26,.29),.38,.39)
t=coat.node_tree;n=t.nodes.new('ShaderNodeTexNoise');n.location=(-650,60);n.inputs['Scale'].default_value=195
u=t.nodes.new('ShaderNodeBump');u.location=(-320,60);u.inputs['Strength'].default_value=.24;u.inputs['Distance'].default_value=.003
t.links.new(n.outputs['Fac'],u.inputs['Height']);t.links.new(u.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
dark=mat('Graphite',(.027,.039,.054),.55)
black=mat('Seal',(.006,.009,.013))
silver=mat('Turned alloy',(.54,.59,.62),.88,.24)
gold=mat('Mandarin',(.98,.19,.024),.28)
white=mat('Opal',(1,.87,.61))
p=white.node_tree.nodes['Principled BSDF'].inputs;p['Emission Color'].default_value=(1,.79,.49,1);p['Emission Strength'].default_value=3
Z=3.12
b.ops.object.empty_add(location=(0,0,Z));pivot=b.context.object;pivot.name='TILT • rotate X'
L=pivot.constraints.new('LIMIT_ROTATION');L.use_limit_x=True;L.min_x=-.65;L.max_x=.65
X=(0,m.pi/2,0);Y=(m.pi/2,0,0)
def finish(name,pos,a,e,h):
 o=b.context.object;o.name=name
 if h:o.parent=pivot
 o.location=pos;o.data.materials.append(a)
 if e:
  q=o.modifiers.new('Machined radius','BEVEL');q.width=e;q.segments=5;q.harden_normals=True
  o.modifiers.new('Normals','WEIGHTED_NORMAL')
 return o
def box(name,pos,d,a,e=.05,h=False):
 b.ops.mesh.primitive_cube_add();o=b.context.object;o.dimensions=d;b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 return finish(name,pos,a,e,h)
def cyl(name,pos,r,d,a,e=.025,h=False,rot=(0,0,0),v=128):
 b.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=d,rotation=rot)
 return finish(name,pos,a,e,h)
cyl('Foot',(0,0,.055),1.54,.11,black)
cyl('Plinth',(0,0,.23),1.64,.31,coat,.105)
cyl('Deck',(0,0,.395),1.48,.055,dark)
box('Bridge',(0,0,.515),(2.96,.58,.2),dark,.085)
for i in [-1,1]:
 box('Fork',(i*1.395,0,1.81),(.17,.58,2.65),dark,.074)
 for x,r,d,a in [(1.24,.25,.22,black),(1.4,.36,.21,dark),(1.525,.279,.09,silver),(1.59,.245,.105,gold),(1.65,.111,.025,dark)]:
  cyl('Trunnion',(i*x,0,Z),r,d,a,.014,False,X)
 cyl('Hex',(i*1.667,0,Z),.062,.015,black,.003,False,X,6)
for r,z,a in [(.24,.446,black),(.196,.487,gold),(.158,.51,dark)]:cyl('Switch',(0,-.98,z),r,.05,a,.012)
box('Index',(0,-1.048,.538),(.025,.092,.009),white,.004)
def barrel(name,y,r,d,a,e=.02):return cyl(name,(0,y,0),r,d,a,e,True,Y)
shell=barrel('Housing',0,1.17,2.68,coat,0)
cut=box('Tool • vent pitch',(0,-.84,1.1),(1.35,.101,.5),black,.045,True)
arr=cut.modifiers.new('Vent count','ARRAY');arr.count=9;arr.use_relative_offset=False;arr.use_constant_offset=True;arr.constant_offset_displace=(0,.21,0)
cut.hide_render=True;cut.display_type='WIRE';cut.hide_set(True)
q=shell.modifiers.new('Vent openings','BOOLEAN');q.object=cut;q.operation='DIFFERENCE'
q=shell.modifiers.new('Edge break','BEVEL');q.width=.022;q.segments=4;q.use_clamp_overlap=False
shell.modifiers.new('Normals','WEIGHTED_NORMAL')
for args in [('Liner',0,1.012,2.78,black),('Tail',1.39,1.135,.16,dark),('Joint',-1.365,1.145,.09,black),('Reveal',-1.418,1.175,.045,gold),('Bezel',-1.56,1.19,.26,dark),('Lip',-1.69,1.07,.055,silver),('Baffle',-1.72,1.026,.05,black),('Reflector',-1.75,.908,.05,silver),('Lens',-1.78,.814,.055,white)]:
 barrel(*args)
for j in range(4):
 a=m.pi/4+j*m.pi/2
 cyl('Retainer',(.968*m.cos(a),-1.751,.968*m.sin(a)),.034,.015,silver,.004,True,Y,6)
pivot.rotation_euler.x=.26
box('Sweep',(0,0,-.12),(200,200,.24),mat('Backdrop',(.19,.226,.265)),0)
s.world=b.data.worlds.new('Studio');s.world.color=(.29,.32,.37)
def aim(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
for pos,w,size in [((-4,-4,8),850,5),((3,4,6),1150,4),((6,-3,4),380,3)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=w;o.data.size=size;aim(o,(0,0,2))
b.ops.object.camera_add(location=(8,-10,7.3));s.camera=o=b.context.object;aim(o,(0,-.13,2.15));o.data.type='ORTHO';o.data.ortho_scale=6.18
b.ops.object.select_all(action='DESELECT');pivot.select_set(True);b.context.view_layer.objects.active=pivot
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':area.spaces.active.region_3d.view_perspective='CAMERA'
s.render.filepath='//hero.png'
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('sample.blend'))
