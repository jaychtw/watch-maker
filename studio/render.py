import bpy as b,os
from mathutils import Vector
s=b.context.scene;s.render.engine='CYCLES';s.cycles.samples=28;s.cycles.use_denoising=False
s.render.resolution_x=840;s.render.resolution_y=1040;s.render.resolution_percentage=100
s.world=b.data.worlds.new('Studio');s.world.color=(.21,.22,.24)
s.render.film_transparent=True
def aim(o):o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler()
b.ops.object.camera_add(location=(4,-12,51));s.camera=b.context.object;aim(s.camera);s.camera.data.type='ORTHO';s.camera.data.ortho_scale=6.85
for pt,w,h,p,c in [((-5,3,5),2,8,660,(1,.94,.85)),((4,0,3),1,6,420,(.83,.92,1)),((1,6,-1),6,2,750,(1,1,1)),((-3,-4,0),5,1,410,(1,.85,.63))]:
 b.ops.object.light_add(type='AREA',location=pt);o=b.context.object;aim(o);o.data.shape='RECTANGLE';o.data.size=w;o.data.size_y=h;o.data.energy=p;o.data.color=c
for n,a in zip(['Hour','Minute','Second'],[.96,-1.047,-2.4]):b.data.objects[n].rotation_euler.z=a
s.render.filepath=os.path.abspath('cycles.png')
b.ops.render.render(write_still=True)
