import math


_degToRad = math.pi / 180
_radToDeg = 180 / math.pi


def _read_string(data):
	s = data.readline()
	return ";".join(s.split(";")[:-1])

def _write_float(f: float):
	# f = f"{f:.7}"
	# f += "0" * (9 - len(f) if f.startswith("-") else 8 - len(f))
	return format(f, ".6f")





class Position:
	def __init__(self):
		self._x = self._y = self._z = 0.0


	@classmethod
	def create(cls, x, y, z):
		pos = cls()
		pos._x = x
		pos._y = y
		pos._z = z
		return pos

	@classmethod
	def from_bytes(cls, b):
		pos = cls()
		pos._read(io.BytesIO(b))
		return pos

	@classmethod
	def from_data(cls, data):
		pos = cls()
		pos._read(data)
		return pos


	def _read(self, data):
		pos = _read_string(data)[2:].split(",")
		self._x = float(pos[0])
		self._y = float(pos[1])
		self._z = float(pos[2])


	def _write(self, data):
		x = _write_float(self._x)
		y = _write_float(self._y)
		z = _write_float(self._z)
		data.write(f"  {x},{y},{z};\t\t\t\t// trans x,y,z\r\n")


	def write_to_data(self, data):
		self._write(data)



	@property
	def x(self):
		return self._x


	@property
	def y(self):
		return self._y


	@property
	def z(self):
		return self._z



	def set_x(self, x: int):
		if x < -3.40282347e+38 or x > 3.40282347e+38:
			raise TypeError(f"The x float must be a float from -3.40282347e+38 - 3.40282347e+38, got {x}")
		self._x = x


	def set_y(self, y: int):
		if y < -3.40282347e+38 or y > 3.40282347e+38:
			raise TypeError(f"The y float must be a float from -3.40282347e+38 - 3.40282347e+38, got {y}")
		self._y = y


	def set_z(self, z: int):
		if z < -3.40282347e+38 or z > 3.40282347e+38:
			raise TypeError(f"The z float must be a float from -3.40282347e+38 - 3.40282347e+38, got {z}")
		self._z = z


	def set_coordinates(self, x: int, y: int, z: int):
		if x < -3.40282347e+38 or x > 3.40282347e+38:
			raise TypeError(f"The x float must be a float from -3.40282347e+38 - 3.40282347e+38, got {x}")
		if y < -3.40282347e+38 or y > 3.40282347e+38:
			raise TypeError(f"The y float must be a float from -3.40282347e+38 - 3.40282347e+38, got {y}")
		if z < -3.40282347e+38 or z > 3.40282347e+38:
			raise TypeError(f"The z float must be a float from -3.40282347e+38 - 3.40282347e+38, got {z}")
		self._x = x
		self._y = y
		self._z = z



class Rotation:
	def __init__(self):
		self._x = self._y = self._z = self._w = 0.0


	@classmethod
	def create(cls, x, y, z, w):
		rot = cls()
		rot._x = x
		rot._y = y
		rot._z = z
		rot._w = w
		return rot

	@classmethod
	def from_bytes(cls, b):
		rot = cls()
		rot._read(io.BytesIO(b))
		return rot

	@classmethod
	def from_data(cls, data):
		rot = cls()
		rot._read(data)
		return rot


	def _read(self, data):
		rot = _read_string(data)[2:].split(",")
		self._x = float(rot[0]) * _radToDeg
		self._y = float(rot[1]) * _radToDeg
		self._z = float(rot[2]) * _radToDeg
		self._w = float(rot[3]) * _radToDeg



	def _write(self, data):
		x = _write_float(self._x * _degToRad)
		y = _write_float(self._y * _degToRad)
		z = _write_float(self._z * _degToRad)
		w = _write_float(self._w * _degToRad)
		data.write(f"  {x},{y},{z},{w};\t\t// Quaternion x,y,z,w\r\n")


	def write_to_data(self, data):
		self._write(data)



	@property
	def x(self):
		return self._x


	@property
	def y(self):
		return self._y


	@property
	def z(self):
		return self._z


	@property
	def w(self):
		return self._w



	def set_x(self, x: int):
		if x < -3.40282347e+38 or x > 3.40282347e+38:
			raise TypeError(f"The x float must be a float from -3.40282347e+38 - 3.40282347e+38, got {x}")
		self._x = x


	def set_y(self, y: int):
		if y < -3.40282347e+38 or y > 3.40282347e+38:
			raise TypeError(f"The y float must be a float from -3.40282347e+38 - 3.40282347e+38, got {y}")
		self._y = y


	def set_z(self, z: int):
		if z < -3.40282347e+38 or z > 3.40282347e+38:
			raise TypeError(f"The z float must be a float from -3.40282347e+38 - 3.40282347e+38, got {z}")
		self._z = z


	def set_w(self, w: int):
		if w < -3.40282347e+38 or w > 3.40282347e+38:
			raise TypeError(f"The w float must be a float from -3.40282347e+38 - 3.40282347e+38, got {w}")
		self._w = w


	def set_coordinates(self, x: int, y: int, z: int):
		if x < -3.40282347e+38 or x > 3.40282347e+38:
			raise TypeError(f"The x float must be a float from -3.40282347e+38 - 3.40282347e+38, got {x}")
		if y < -3.40282347e+38 or y > 3.40282347e+38:
			raise TypeError(f"The y float must be a float from -3.40282347e+38 - 3.40282347e+38, got {y}")
		if z < -3.40282347e+38 or z > 3.40282347e+38:
			raise TypeError(f"The z float must be a float from -3.40282347e+38 - 3.40282347e+38, got {z}")
		self._x = x
		self._y = y
		self._z = z





class VPD_Bone:
	def __init__(self):
		self._registered_bone_name = ""
		self._trs = Position()
		self._rot = Rotation()


	@classmethod
	def from_bytes(cls, b):
		bone = cls()
		bone._read(io.BytesIO(b))
		return bone

	@classmethod
	def from_data(cls, data):
		bone = cls()
		bone._read(data)
		return bone


	def _read(self, data):
		self._registered_bone_name = data.readline().split("{", 1)[1][:-1]
		self._trs = Position.from_data(data)
		self._rot = Rotation.from_data(data)
		data.readlines(2)


	def _write(self, data, i):
		data.write(f"Bone{i}{'{'}{self._registered_bone_name}\r\n")
		self._trs.write_to_data(data)
		self._rot.write_to_data(data)
		data.write("}\r\n\r\n")


	def write_to_data(self, data, i):
		self._write(data, i)



	@property
	def registered_bone_name(self):
		return self._registered_bone_name


	@property
	def translation(self):
		return self._trs


	@property
	def rotation(self):
		return self._rot



	def set_registered_bone_name(self, bone_name: str):
		self._registered_bone_name = bone_name





class VPD_Morph:
	def __init__(self):
		self._registered_morph_name = ""
		self._val = 0.0


	@classmethod
	def from_bytes(cls, b):
		bone = cls()
		bone._read(io.BytesIO(b))
		return bone

	@classmethod
	def from_data(cls, data):
		bone = cls()
		bone._read(data)
		return bone


	def _read(self, data):
		self._registered_morph_name = data.readline().split("{", 1)[1][:-1]
		self._val = float(_read_string(data))
		data.readlines(2)


	def _write(self, data, i):
		data.write(f"Morph{i}{'{'}{self._registered_morph_name}\r\n")
		data.write(f"  {_write_float(self._val)};\t\t\t\t// weight\r\n")
		data.write("}\r\n\r\n")


	def write_to_data(self, data, i):
		self._write(data, i)



	@property
	def registered_morph_name(self):
		return self._registered_morph_name


	@property
	def value(self):
		return self._val



	def set_registered_morph_name(self, morph_name: str):
		self._registered_morph_name = morph_name


	def set_value(self, value: float):
		if value < 0 or value > 1.0:
			raise TypeError(f"The value float must be a float from 0 - 1.0, got {value}")
		self._value = value








class VPD:
	def __init__(self):
		self._version = 1
		self._registered_model_name = ""
		self._bones = []
		self._morphs = []


	@classmethod
	def from_file(cls, fp):
		vpd = cls()

		with open(fp, "r", encoding="SJIS") as f:
			vpd._read(f)

		return vpd



	def _read(self, data):
		version = data.readline()[:-1]
		if version == "Vocaloid Pose Data file":
			self._version = 1
		else:
			raise ValueError(f"VPD version '{version}' is not supported!")

		data.readline()
		self._registered_model_name = _read_string(data)
		bone_n = int(_read_string(data))
		data.readline()

		self._bones = []
		for i in range(bone_n):
			self._bones.append(VPD_Bone.from_data(data))

		self._morphs = []
		while True:
			try:
				self._morphs.append(VPD_Morph.from_data(data))
			except:
				break


	def _write(self, data):
		if self._version != 1:
			raise ValueError(f"VPD version '{version}' is not supported!")

		data.write("Vocaloid Pose Data file\r\n\r\n")
		data.write(f"{self._registered_model_name};\t\t// 親ファイル名\r\n")
		data.write(f"{len(self._bones)};\t\t\t\t// 総ポーズボーン数\r\n\r\n")

		for i in range(len(self._bones)):
			self._bones[i].write_to_data(data, i)

		if len(self._morphs) > 0:
			for i in range(len(self._morphs)):
				self._morphs[i].write_to_data(data, i)
			data.write("\r\n")



	@property
	def version(self):
		return self._version


	@property
	def registered_model_name(self):
		return self._registered_model_name


	@property
	def bones(self):
		return self._bones


	@property
	def morphs(self):
		return self._morphs



	def set_registered_model_name(self, model_name: str):
		self._registered_model_name = model_name


	def save(self, fp):
		with open(fp, "w", encoding="SJIS") as f:
			self._write(f)


	def replace_bone_name(self, old_bone_name: str, new_bone_name: str):

		i = 0
		for bone in self._bones:
			if bone.registered_bone_name == old_bone_name:
				bone.set_registered_bone_name(new_bone_name)
				i += 1


	def replace_morph_name(self, old_morph_name: str, new_morph_name: str):

		i = 0
		for morph in self._morphs:
			if morph.registered_morph_name == old_morph_name:
				morph.set_registered_morph_name(new_morph_name)
				i += 1

		return i





if __name__ == "__main__":
	import sys
	import os

	def log(s):
		print(f"[VPD] {s}")

	if len(sys.argv) < 2:
		log(f"Usage: 'python \"{sys.argv[0]}\" <file.vmd>'")
		sys.exit(1)

	fp = sys.argv[1]
	if not os.path.exists(fp):
		log(f"[Error]: File '{fp}' doesn't exists!")
		sys.exit(1)

	vpd = VPD.from_file(fp)
	print(f"Replaced: {vpd.replace_morph_name('右足ＩＫ', 'Hello, World!')}")
	vpd.save(f"{fp.split('.')[0]}_new.vpd")

	log(f"Version: {vpd.version}")
	log(f"Registered for model: {vpd.registered_model_name}")
	log(f" - Bones:  {len(vpd.bones)}")
	log(f" - Morphs: {len(vpd.morphs)}")
