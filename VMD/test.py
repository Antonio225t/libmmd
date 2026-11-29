import sys

from vmd import VMD



fp = sys.argv[1]
vmd = VMD.from_file(fp)
# print(f"Replaced {vmd.replace_bone_name('左足ＩＫ', 'Hello, World!')} bone names!")
# i = 0
# for bone in vmd.bones:
# 	# if bone.rotation.y != 0:
# 	# 	print(bone.registered_bone_name, bone.rotation.y)
# 	# 	print(bone.frame)
# 	if bone.registered_bone_name == "Hello, World!":
# 		i += 1
# print(i)

for camera in vmd.cameras:
	print(camera.prespective)
	break

for ik in vmd.iks:
	for ik_bone in ik.ik_bones:
		print(ik_bone.registered_bone_name)

vmd.save(fp[:-4] + "_new.vmd")
