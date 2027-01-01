"""블렌더에서 GLB가 열리는지, 파츠 이름·크기·방향·그림 입히기가 맞는지 확인한다"""
import bpy,json,sys,mathutils
O=sys.argv[1]
for n in('haru','moa','sia','teacher'):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f'{O}/{n}/{n}_parts.glb');bpy.context.view_layer.update()
    m=json.load(open(f'{O}/{n}/parts.json'));M=[o for o in bpy.data.objects if o.type=='MESH'];W={k for k,e in m['parts'].items() if 'mesh' in e}
    C=[o.matrix_world@mathutils.Vector(c) for o in M for c in o.bound_box];lo=[min(c[i] for c in C) for i in range(3)];hi=[max(c[i] for c in C) for i in range(3)]
    L=bpy.data.objects.get('hand_L');cx=sum((L.matrix_world@mathutils.Vector(c)).x for c in L.bound_box)/8
    print('BL',n,'메시',len(M),'이름 차이',W^{o.name for o in M},'키 %.3fm'%(hi[2]-lo[2]),'hand_L x=%.2f'%cx,'재질',len(bpy.data.materials),'그림',len(bpy.data.images),'관절',sum(o.name.startswith('J_') for o in bpy.data.objects))
