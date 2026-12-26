import bpy as b,math,os
s=b.context.scene
p=b.context.preferences.addons['cycles'].preferences
p.compute_device_type='CUDA';p.refresh_devices()
for d in p.devices:d.use=d.type=='CUDA'
if any(d.use for d in p.devices):s.cycles.device='GPU'
print('DEVICE',s.cycles.device,flush=True)
def render(name):
 s.render.filepath=os.path.abspath(name+'.png');b.ops.render.render(write_still=True)
if 'check' not in os.path.dirname(b.data.filepath):render('hero')
else:
 print('EXTERNAL',list(b.utils.blend_paths()),'LINKS',len(b.data.libraries))
 o=b.data.objects['Housing']
 def test():
  b.context.view_layer.update()
  print('TEST',b.data.objects['TILT • rotate X'].rotation_euler.x,b.data.objects['Tool • vent pitch'].modifiers['Vent count'].count,len(o.evaluated_get(b.context.evaluated_depsgraph_get()).data.polygons),flush=True)
 test()
 b.data.objects['TILT • rotate X'].rotation_euler.x=-.31
 b.data.objects['Tool • vent pitch'].modifiers['Vent count'].count=6
 t=o.data.materials[0].node_tree
 t.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.86,.32,.045,1)
 t.nodes['Principled BSDF'].inputs['Roughness'].default_value=.55
 t.nodes['Noise Texture'].inputs['Scale'].default_value=95
 test();render('variant')
 a=o.data.materials[0]
 for obj in s.objects:
  if obj.type=='MESH' and obj.name!='Sweep':obj.hide_render=True
 for i in [-1,1]:
  b.ops.mesh.primitive_uv_sphere_add(segments=128,ring_count=80,radius=1.28,location=(1.12*i,.896*i,1.28))
  b.ops.object.shade_smooth()
  c=a.copy()
  if i<0:
   nt=c.node_tree.nodes;nt['Principled BSDF'].inputs['Base Color'].default_value=(.045,.26,.29,1)
   nt['Principled BSDF'].inputs['Roughness'].default_value=.39;nt['Noise Texture'].inputs['Scale'].default_value=195
  b.context.object.data.materials.append(c)
 s.camera.location.z-=.87;s.camera.location.y+=.13
 s.render.resolution_x=1600;s.render.resolution_y=900
 render('coatings')
