"""Light groups: render once, relight for ever. Every lamp or tube belongs to a group; each group is denoised on its own
and saved as linear light, so the moods are mixes of one render and nothing in the frame can move between them."""
import os, glob, numpy as np
def set_group(objs,name):
    for o in objs: o.lightgroup=name
def render_groups(path,w,h,samples,threshold=.03,alpha=True,prefilter='ACCURATE',pct=100):
    """writes <path>.npz: float16 arrays, one RGB per group plus 'alpha' (premultiplied, linear Rec.709)"""
    import bpy, time
    s=bpy.context.scene; vl=s.view_layers[0]; r=s.render; t0=time.time()
    names=sorted({o.lightgroup for o in s.objects if o.lightgroup}|({s.world.lightgroup} if s.world.lightgroup else set()))
    for n in names:
        if n not in vl.lightgroups: bpy.ops.scene.view_layer_add_lightgroup(name=n)
    r.film_transparent=alpha; r.resolution_x,r.resolution_y,r.resolution_percentage=w,h,pct
    s.cycles.samples=samples; s.cycles.adaptive_threshold=threshold; s.cycles.use_denoising=False; vl.cycles.denoising_store_passes=True
    s.use_nodes=True; t=s.node_tree; t.nodes.clear(); L=t.links.new; rl=t.nodes.new('CompositorNodeRLayers'); out=t.nodes.new('CompositorNodeOutputFile')
    d,f=os.path.split(path); out.base_path=path+'_'; out.format.file_format='OPEN_EXR_MULTILAYER'; out.format.color_depth='16'; out.format.color_mode='RGBA'; out.layer_slots.clear()
    for n in names:
        dn=t.nodes.new('CompositorNodeDenoise'); dn.prefilter=prefilter; dn.use_hdr=True
        L(rl.outputs['Combined_'+n],dn.inputs[0]); L(rl.outputs['Denoising Normal'],dn.inputs['Normal']); L(rl.outputs['Denoising Albedo'],dn.inputs['Albedo']); out.layer_slots.new(n); L(dn.outputs[0],out.inputs[n])
    out.layer_slots.new('alpha'); L(rl.outputs['Alpha'],out.inputs['alpha'])
    bpy.ops.render.render(); p=glob.glob(path+'_*.exr')[0]
    import OpenEXR; ch=OpenEXR.File(p,separate_channels=True).channels(); D={}
    for n in names: D[n]=np.stack([ch[f'{n}.{c}'].pixels for c in 'RGB'],-1).astype(np.float16)
    k=[c for c in ch if c.startswith('alpha')][0]; D['alpha']=ch[k].pixels.astype(np.float16)
    np.savez(path+'.npz',**D); os.remove(p); print('GROUPS',path,names,D['alpha'].shape,round(time.time()-t0),'s',flush=True); return D

def white_neon(M):
    """every tube burns white here; its colour is chosen in the mix. Unlit it is dark glass."""
    from lib import emit
    import bpy
    def tube_mat(name,skin,core,cast):
        m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; N=t.nodes.new; L=t.links.new; b=t.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value=(.02,.012,.018,1); b.inputs['Roughness'].default_value=.10; b.inputs['Coat Weight'].default_value=1; b.inputs['Coat Roughness'].default_value=.03; b.inputs['Emission Color'].default_value=(1,1,1,1)
        lp=N('ShaderNodeLightPath'); lw=N('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; fr=N('ShaderNodeMapRange'); fr.interpolation_type='SMOOTHSTEP'
        for i,v in zip((1,2,3,4),(.05,.40,core,skin)): fr.inputs[i].default_value=v
        L(lw.outputs['Facing'],fr.inputs[0]); mx=N('ShaderNodeMix'); mx.data_type='FLOAT'; mx.inputs[3].default_value=cast; L(lp.outputs['Is Diffuse Ray'],mx.inputs[0]); L(fr.outputs[0],mx.inputs[2]); L(mx.outputs[0],b.inputs['Emission Strength']); return m
    for n in('nP','nPs','nA','nAs','nO','nC'): M[n]=tube_mat(n,.95,1.9,6.5)
    return tube_mat
def group_by_material(objs,table,default=None):
    """table: {material name prefix: group}"""
    for o in objs:
        ms=getattr(o.data,'materials',None)
        if not ms or not ms[0]: continue
        for k,g in table.items():
            if ms[0].name.split('.')[0]==k: o.lightgroup=g; break
        else:
            if default: o.lightgroup=default
