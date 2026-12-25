"""The one camera every gameplay layer is rendered through, and helpers to split the scene into layers.
World: metres, z up, table centre at the origin, table top at z=TOP, camera looks toward +y.
Plate space: pixels of the full master frame, MW x MH, origin top left."""
import sys, json, math
from room import *
from bpy_extras.object_utils import world_to_camera_view
MW,MH=2880,1440
CAM=dict(loc=(0,-3.75,2.12),target=(0,0,1.41),lens=24.0)   # locked: every layer in the game depends on it
def master_camera(focus=(0,-.17,1.72),f=8):
    return camera(CAM['loc'],CAM['target'],CAM['lens'],focus,f)
def dealer_root():
    root=link(bpy.data.objects.new('root',None)); root.location=(0,.06,TOP-.02); root.scale=(1.16,)*3; return root
def project(p):
    s=bpy.context.scene; s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage=MW,MH,100
    bpy.context.view_layer.update(); c=world_to_camera_view(s,s.camera,Vector(p)); return [round(c.x*MW,2),round((1-c.y)*MH,2)]
def full_scene(**k):
    s=reset(); materials(); build_room(**k); build_table(); lights(); chromeworld(.35); return s
def new_since(before): return [o for o in bpy.context.scene.objects if o not in before]
def hide_from_camera(objs):   # still seen in reflections, still casts light and shadow
    for o in objs: o.visible_camera=False
def holdout(objs):
    for o in objs: o.is_holdout=True
def shoot(path,scale=1.0,samples=48,crop=None,alpha=False,threshold=.03):
    """crop=(x0,y0,x1,y1) in plate pixels; scale=2 renders that crop at twice plate resolution"""
    s=bpy.context.scene; r=s.render; r.film_transparent=alpha; r.image_settings.color_mode='RGBA' if alpha else 'RGB'; s.cycles.adaptive_threshold=threshold
    if crop:
        x0,y0,x1,y1=crop; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x=x0/MW,x1/MW; r.border_min_y,r.border_max_y=1-y1/MH,1-y0/MH
    else: r.use_border=False
    render(path,round(MW*scale),round(MH*scale),samples)
