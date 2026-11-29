import struct
import io
import math


def _read_name(b):
	s = bytearray()
	for i in range(len(b)):
		c = b[i]
		if c == 0:
			break
		s.append(c)
	return s.decode("SJIS")

def _write_name(s, limit):
	s = s.encode("SJIS")
	s = s + (b"\x00" * (max(0, limit - len(s))))
	return s



_degToRad = math.pi / 180
_radToDeg = 180 / math.pi



class Position:
	def __init__(self):
		self._x = self._y = self._z = 0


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

		pos = struct.unpack("<fff", data.read(12))
		self._x = pos[0]
		self._y = pos[1]
		self._z = pos[2]


	def _write(self, data):
		data.write(struct.pack("<fff", self._x, self._y, self._z))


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

		rot = struct.unpack("<ffff", data.read(16))
		self._x = rot[0] * _radToDeg
		self._y = rot[1] * _radToDeg
		self._z = rot[2] * _radToDeg
		self._w = rot[3] * _radToDeg


	def _write(self, data):
		x = self._x * _degToRad
		y = _degToRad
		z = self._z * _degToRad
		w = self._w * _degToRad
		data.write(struct.pack("<ffff", x, y, z, w))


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




class VMD_InterpolationCurve():
	def __init__(self):
		self._x = (20, 107)
		self._y = (20, 107)


	def __repr__(self):
		return f"<VMD_InterpolationCurve x='({self._x[0]}, {self._x[1]})', y='({self._y[0]}, {self._y[1]})'>"


	@classmethod
	def create(cls, x, y):
		ic = cls()
		ic._x = x
		ic._y = y
		return ic

	@classmethod
	def from_bytes(cls, b):
		ic = cls()
		ic._read(io.BytesIO(b))
		return ic

	@classmethod
	def from_data(cls, data, x_invert=False):
		ic = cls()
		ic._read(data, x_invert)
		return ic


	def _read(self, data, x_invert=False):
		ic = struct.unpack("<b3xb3xb3xb3x", data.read(16))

		self._x = (ic[0], ic[1]) if not x_invert else (ic[1], ic[0]) # Why...
		self._y = (ic[2], ic[3])


	def _write(self, data, x_invert=False):
		xx = self._x[0] if not x_invert else self._x[1] # Why...
		xy = self._x[1] if not x_invert else self._x[0] # Why...
		yx = self._y[0]
		yy = self._y[1]
		data.write(struct.pack("<b3xb3xb3xb3x", xx, xy, yx, yy))


	def write_to_data(self, data, x_invert=False):
		self._write(data, x_invert)



	@property
	def x(self):
		return self._x


	@property
	def y(self):
		return self._y



	def set_x(self, x: (int, int)):
		if x[0] < 0 or x[0] > 127:
			raise TypeError(f"The x number (first value) must be a number from 0 - 127, got {x[0]}")
		if x[1] < 0 or x[1] > 127:
			raise TypeError(f"The x number (second value) must be a number from 0 - 127, got {x[1]}")
		self._x = x


	def set_y(self, y: (int, int)):
		if y[0] < 0 or y[0] > 127:
			raise TypeError(f"The y number (first value) must be a number from 0 - 127, got {y[0]}")
		if y[1] < 0 or y[1] > 127:
			raise TypeError(f"The y number (second value) must be a number from 0 - 127, got {y[1]}")
		self._y = y




class VMD_BoneKeyframe:
	def __init__(self):
		self._registered_bone_name = ""
		self._frame = 0

		self._pos = Position()
		self._rot = Rotation()

		self._inter_curve_x = VMD_InterpolationCurve()
		self._inter_curve_y = VMD_InterpolationCurve()
		self._inter_curve_z = VMD_InterpolationCurve()
		self._inter_curve_rot = VMD_InterpolationCurve()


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
		self._registered_bone_name = _read_name(data.read(15))
		self._frame = struct.unpack("<I", data.read(4))[0]

		self._pos = Position.from_data(data)
		self._rot = Rotation.from_data(data)


		self._inter_curve_x = VMD_InterpolationCurve.from_data(data)
		self._inter_curve_y = VMD_InterpolationCurve.from_data(data)
		self._inter_curve_z = VMD_InterpolationCurve.from_data(data)
		self._inter_curve_rot = VMD_InterpolationCurve.from_data(data, True) # Why...


	def _write(self, data):
		data.write(_write_name(self._registered_bone_name, 15))
		data.write(struct.pack("<I", self._frame))

		self._pos.write_to_data(data)
		self._rot.write_to_data(data)

		self._inter_curve_x.write_to_data(data)
		self._inter_curve_y.write_to_data(data)
		self._inter_curve_z.write_to_data(data)
		self._inter_curve_rot.write_to_data(data, True) # Why...


	def write_to_data(self, data):
		self._write(data)



	@property
	def frame(self):
		return self._frame


	@property
	def registered_bone_name(self):
		return self._registered_bone_name


	@property
	def position(self):
		return self._pos


	@property
	def rotation(self):
		return self._rot


	@property
	def interpolation_curve_x(self):
		return self._inter_curve_x


	@property
	def interpolation_curve_y(self):
		return self._inter_curve_y


	@property
	def interpolation_curve_z(self):
		return self._inter_curve_z


	@property
	def interpolation_curve_rotation(self):
		return self._inter_curve_rot



	def set_frame(self, frame_number: int):
		if frame_number < 0 or frame_number > 4294967295:
			raise TypeError(f"The frame number must be a number from 0 - 4294967295, got {frame_number}")
		self._frame = frame_number


	def set_registered_bone_name(self, bone_name: str):
		enc_bone_name = bone_name.encode("SJIS")
		if len(enc_bone_name) > 15:
			raise TypeError(f"The morph name must be in the length of 15, got '{bone_name}' (length: {len(enc_bone_name)} in bytes excluding null terminator!)")
		self._registered_bone_name = bone_name


	def set_value(self, value: float):
		if value < 0 or value > 1.0:
			raise TypeError(f"The value float must be a float from 0 - 1.0, got {value}")
		self._value = value




class VMD_MorphKeyframe:
	def __init__(self):
		self._registered_morph_name = ""
		self._frame = 0

		self._value = 0.0


	@classmethod
	def from_bytes(cls, b):
		morph = cls()
		morph._read(io.BytesIO(b))
		return morph

	@classmethod
	def from_data(cls, data):
		morph = cls()
		morph._read(data)
		return morph


	def _read(self, data):
		self._registered_morph_name = _read_name(data.read(15))
		self._frame = struct.unpack("<I", data.read(4))[0]

		self._value = struct.unpack("<f", data.read(4))[0]


	def _write(self, data):
		data.write(_write_name(self._registered_morph_name, 15))
		data.write(struct.pack("<If", self._frame, self._value))


	def write_to_data(self, data):
		self._write(data)



	@property
	def frame(self):
		return self._frame


	@property
	def registered_morph_name(self):
		return self._registered_morph_name


	@property
	def value(self):
		return self._value



	def set_frame(self, frame_number: int):
		if frame_number < 0 or frame_number > 4294967295:
			raise TypeError(f"The frame number must be a number from 0 - 4294967295, got {frame_number}")
		self._frame = frame_number


	def set_registered_morph_name(self, morph_name: str):
		enc_morph_name = morph_name.encode("SJIS")
		if len(enc_morph_name) > 15:
			raise TypeError(f"The morph name must be in the length of 15, got '{morph_name}' (length: {len(enc_morph_name)} in bytes excluding null terminator!)")
		self._registered_morph_name = morph_name


	def set_value(self, value: float):
		if value < 0 or value > 1.0:
			raise TypeError(f"The value float must be a float from 0 - 1.0, got {value}")
		self._value = value




class CameraRotation:
	def __init__(self):
		self._x = self._y = self._z = 0.0


	@classmethod
	def create(cls, x, y, z):
		rot = cls()
		rot._x = x
		rot._y = y
		rot._z = z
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

		rot = struct.unpack("<fff", data.read(12))
		self._x = (-rot[0]) * _radToDeg
		self._y = rot[1] * _radToDeg
		self._z = rot[2] * _radToDeg


	def _write(self, data):
		x = -(self._x * _degToRad)
		y = self._y * _degToRad
		z = self._z * _degToRad
		data.write(struct.pack("<fff", x, y, z))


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



class VMD_CameraInterpolationCurve():
	def __init__(self):
		self._x = (20, 107)
		self._y = (20, 107)


	@classmethod
	def create(cls, x, y):
		ic = cls()
		ic._x = x
		ic._y = y
		return ic

	@classmethod
	def from_bytes(cls, b):
		ic = cls()
		ic._read(io.BytesIO(b))
		return ic

	@classmethod
	def from_data(cls, data):
		ic = cls()
		ic._read(data)
		return ic


	def _read(self, data):
		ic = struct.unpack("<bbbb", data.read(4))

		self._x = (ic[0], ic[2])
		self._y = (ic[1], ic[3])


	def _write(self, data):
		data.write(struct.pack("<bbbb", self._x[0], self._y[0], self._x[1], self._y[1]))


	def write_to_data(self, data):
		self._write(data)



	@property
	def x(self):
		return self._x


	@property
	def y(self):
		return self._y



	def set_x(self, x: (int, int)):
		if x[0] < 0 or x[0] > 127:
			raise TypeError(f"The x number (first value) must be a number from 0 - 127, got {x[0]}")
		if x[1] < 0 or x[1] > 127:
			raise TypeError(f"The x number (second value) must be a number from 0 - 127, got {x[1]}")
		self._x = x


	def set_y(self, y: (int, int)):
		if y[0] < 0 or y[0] > 127:
			raise TypeError(f"The y number (first value) must be a number from 0 - 127, got {y[0]}")
		if y[1] < 0 or y[1] > 127:
			raise TypeError(f"The y number (second value) must be a number from 0 - 127, got {y[1]}")
		self._y = y




class VMD_CameraKeyframe:
	def __init__(self):
		self._frame = 0

		self._distance = 0.0
		self._pos = Position()
		self._rot = CameraRotation()

		self._inter_curve_x = VMD_CameraInterpolationCurve()
		self._inter_curve_y = VMD_CameraInterpolationCurve()
		self._inter_curve_z = VMD_CameraInterpolationCurve()
		self._inter_curve_rot = VMD_CameraInterpolationCurve()
		self._inter_curve_dist = VMD_CameraInterpolationCurve()
		self._inter_curve_fov = VMD_CameraInterpolationCurve()

		self._fov = 15

		self._prespective = True


	@classmethod
	def from_bytes(cls, b):
		camera = cls()
		camera._read(io.BytesIO(b))
		return camera

	@classmethod
	def from_data(cls, data):
		camera = cls()
		camera._read(data)
		return camera


	def _read(self, data):
		self._frame = struct.unpack("<I", data.read(4))[0]

		self._distance = -struct.unpack("<f", data.read(4))[0]
		self._pos = Position.from_data(data)
		self._rot = CameraRotation.from_data(data)

		self._inter_curve_x = VMD_CameraInterpolationCurve.from_data(data)
		self._inter_curve_y = VMD_CameraInterpolationCurve.from_data(data)
		self._inter_curve_z = VMD_CameraInterpolationCurve.from_data(data)
		self._inter_curve_rot = VMD_CameraInterpolationCurve.from_data(data)
		self._inter_curve_dist = VMD_CameraInterpolationCurve.from_data(data)
		self._inter_curve_fov = VMD_CameraInterpolationCurve.from_data(data)

		self._fov = struct.unpack("<I", data.read(4))[0]

		self._prespective = True if struct.unpack("<B", data.read(1))[0] == 0 else False # This is "disabled prespective" but we're having it as "prespective" as in "enabled prespective" so the if this == 0 then the prespective is enabled.


	def _write(self, data):
		data.write(struct.pack("<If", self._frame, -self._distance))

		self._pos.write_to_data(data)
		self._rot.write_to_data(data)

		self._inter_curve_x.write_to_data(data)
		self._inter_curve_y.write_to_data(data)
		self._inter_curve_z.write_to_data(data)
		self._inter_curve_rot.write_to_data(data)
		self._inter_curve_dist.write_to_data(data)
		self._inter_curve_fov.write_to_data(data)

		data.write(struct.pack("<IB", self._fov, 0 if self._prespective == False else 1))


	def write_to_data(self, data):
		self._write(data)



	@property
	def frame(self):
		return self._frame


	@property
	def distance(self):
		return self._distance


	@property
	def position(self):
		return self._pos


	@property
	def rotation(self):
		return self._rotation


	@property
	def fov(self):
		return self._fov


	@property
	def prespective(self):
		return self._prespective


	@property
	def interpolation_curve_x(self):
		return self._inter_curve_x


	@property
	def interpolation_curve_y(self):
		return self._inter_curve_y


	@property
	def interpolation_curve_z(self):
		return self._inter_curve_z


	@property
	def interpolation_curve_rotation(self):
		return self._inter_curve_rotation


	@property
	def interpolation_curve_distance(self):
		return self._inter_curve_distance


	@property
	def interpolation_curve_fov(self):
		return self._inter_curve_fov



	def set_frame(self, frame_number: int):
		if frame_number < 0 or frame_number > 4294967295:
			raise TypeError(f"The frame number must be a number from 0 - 4294967295, got {frame_number}")
		self._frame = frame_number


	def set_distance(self, distance: float):
		if distance < -3.40282347e+38 or distance > 3.40282347e+38:
			raise TypeError(f"The distance float must be a float from -3.40282347e+38 - 3.40282347e+38, got {distance}")
		self._distance = distance


	def set_prespective(self, prespective: bool):
		self._prespective = prespective


	def set_fov(self, fov: int):
		if fov < -2147483648 or fov > 2147483647:
			raise TypeError(f"The fov number must be a number from -2147483648 - 2147483647, got {fov}")
		self._fov = fov







class VMD_LightKeyframe:
	def __init__(self):
		self._frame = 0

		self._r = self._g = self._b = 0.0
		self._dir = Position()


	@classmethod
	def from_bytes(cls, b):
		light = cls()
		light._read(io.BytesIO(b))
		return light

	@classmethod
	def from_data(cls, data):
		light = cls()
		light._read(data)
		return light


	def _read(self, data):
		self._frame = struct.unpack("<I", data.read(4))[0]

		rgb = struct.unpack("<fff", data.read(12))
		self._r = rgb[0] * 256
		self._g = rgb[1] * 256
		self._b = rgb[2] * 256

		self._dir = Position.from_data(data)


	def _write(self, data):
		r = self._r / 256
		g = self._g / 256
		b = self._b / 256
		data.write(struct.pack("<Ifff", self._frame, r, g, b))
		self._dir.write_to_data(data)


	def write_to_data(self, data):
		self._write(data)



	@property
	def frame(self):
		return self._frame


	@property
	def red(self):
		return self._r


	@property
	def green(self):
		return self._g


	@property
	def blue(self):
		return self._b


	@property
	def direction(self):
		return self._dir



	def set_frame(self, frame_number: int):
		if frame_number < 0 or frame_number > 4294967295:
			raise TypeError(f"The frame number must be a number from 0 - 4294967295, got {frame_number}")
		self._frame = frame_number


	def set_red(self, red: float):
		if red < 0 or red > 256.0:
			raise TypeError(f"The red float must be a float from 0 - 256.0, got {red}")
		self._r = red


	def set_green(self, green: float):
		if green < 0 or green > 256.0:
			raise TypeError(f"The green float must be a float from 0 - 256.0, got {green}")
		self._g = green


	def set_blue(self, blue: float):
		if blue < 0 or blue > 256.0:
			raise TypeError(f"The blue float must be a float from 0 - 256.0, got {blue}")
		self._b = blue


	def set_color(self, red: float, green: float, blue: float):
		if red < 0 or red > 256.0:
			raise TypeError(f"The red float must be a float from 0 - 256.0, got {red}")
		if green < 0 or green > 256.0:
			raise TypeError(f"The green float must be a float from 0 - 256.0, got {green}")
		if blue < 0 or blue > 256.0:
			raise TypeError(f"The blue float must be a float from 0 - 256.0, got {blue}")
		self._r = red
		self._g = green
		self._b = blue







class VMD_ShadowKeyframe:
	def __init__(self):
		self._frame = 0

		# 0 = OFF
		# 1 = MODE1
		# 2 = MODE2
		self._mode = 1
		self._distance = 0.0


	def __repr__(self):
		return f"<ShadowKeyFrame frame='{self._frame}', mode='{self._mode}', distance='{self._distance}'>"


	@classmethod
	def from_bytes(cls, b):
		shadow = cls()
		shadow._read(io.BytesIO(b))
		return shadow

	@classmethod
	def from_data(cls, data):
		shadow = cls()
		shadow._read(data)
		return shadow


	def _read(self, data):
		self._frame = struct.unpack("<I", data.read(4))[0]

		d = struct.unpack("<Bf", data.read(5))
		self._mode = d[0]
		self._distance = d[1]


	def _write(self, data):
		data.write(struct.pack("<IBf", self._frame, self._mode, self._distance))


	def write_to_data(self, data):
		self._write(data)



	@property
	def frame(self):
		return self._frame


	@property
	def mode(self):
		return self._mode


	@property
	def distance(self):
		return self._distance



	def set_frame(self, frame_number: int):
		if frame_number < 0 or frame_number > 4294967295:
			raise TypeError(f"The frame number must be a number from 0 - 4294967295, got {frame_number}")
		self._frame = frame_number


	def set_mode(self, mode: int):
		if mode < 0 or mode > 2:
			raise TypeError(f"The mode number must be a number from 0 - 2, got {mode}")
		self._mode = mode


	def set_distance(self, distance: float):
		if distance < -3.40282347e+38 or distance > 3.40282347e+38:
			raise TypeError(f"The distance float must be a float from -3.40282347e+38 - 3.40282347e+38, got {distance}")
		self._distance = distance




class VMD_IKBone():
	def __init__(self):
		self._registered_bone_name = ""
		self._active = True


	def __repr__(self):
		return f"<VMD_IKBone registered_bone_name='{self._registered_bone_name}', active='{self._active}'>"


	@classmethod
	def create(cls, registered_bone_name, active):
		ic = cls()
		ic._registered_bone_name = registered_bone_name
		ic._active = active
		return ic

	@classmethod
	def from_bytes(cls, b):
		ic = cls()
		ic._read(io.BytesIO(b))
		return ic

	@classmethod
	def from_data(cls, data):
		ic = cls()
		ic._read(data)
		return ic


	def _read(self, data):
		self._registered_bone_name = _read_name(data.read(20))
		self._active = False if struct.unpack("<B", data.read(1))[0] == 0 else True


	def _write(self, data):
		data.write(_write_name(self._registered_bone_name, 20))
		data.write(struct.pack("<B", 0 if self._active == False else 1))


	def write_to_data(self, data):
		self._write(data)



	@property
	def registered_bone_name(self):
		return self._registered_bone_name


	@property
	def active(self):
		return self._active



	def set_registered_bone_name(self, bone_name: str):
		enc_bone_name = bone_name.encode("SJIS")
		if len(enc_bone_name) > 20:
			raise TypeError(f"The bone name must be in the length of 20, got '{bone_name}' (length: {len(enc_bone_name)} in bytes excluding null terminator!)")
		self._registered_bone_name = bone_name


	def set_active(self, b: bool):
		self._active = b




class VMD_IKKeyframe:
	def __init__(self):
		self._frame = 0

		self._disp = True
		self._ik_bones = []


	def __repr__(self):
		return f"<IKKeyFrame frame='{self._frame}', disposition='{self._disp}', ik_bones='{len(self._ik_bones)}'>"


	@classmethod
	def from_bytes(cls, b):
		ik = cls()
		ik._read(io.BytesIO(b))
		return ik

	@classmethod
	def from_data(cls, data):
		ik = cls()
		ik._read(data)
		return ik


	def _read(self, data):
		self._frame = struct.unpack("<I", data.read(4))[0]

		d = struct.unpack("<BI", data.read(5))
		self._disp = False if d[0] == 0 else True

		self._ik_bones = []
		for i in range(d[1]):
			self._ik_bones.append(VMD_IKBone.from_data(data))


	def _write(self, data):
		disp = 0 if self._disp == False else 1
		len_ik_bones = len(self._ik_bones)
		data.write(struct.pack("<IBI", self._frame, disp, len_ik_bones))

		for ik_bone in self._ik_bones:
			ik_bone.write_to_data(data)


	def write_to_data(self, data):
		self._write(data)



	@property
	def frame(self):
		return self._frame


	@property
	def disposition(self):
		return self._disp


	@property
	def ik_bones(self):
		return self._ik_bones



	def set_frame(self, frame_number: int):
		if frame_number < 0 or frame_number > 4294967295:
			raise TypeError(f"The frame number must be a number from 0 - 4294967295, got {frame_number}")
		self._frame = frame_number


	def set_disposition(self, disposition: bool):
		self._disp = disposition







class VMD:
	def __init__(self):
		self._version = 1
		self._registered_model_name = ""

		self._bones = []
		self._morphs = []
		self._cameras = []
		self._lights = []
		self._shadows = []
		self._iks = []


	def __repr__(self):
		return f"<VMD Version='{self._version}', registered_model_name='{self._registered_model_name}', bones='{len(self._bones)}', morphs='{len(self._morphs)}', cameras='{len(self._cameras)}', lights='{len(self._lights)}', shadows='{len(self._shadows)}', iks='{len(self._iks)}'>"


	@classmethod
	def from_file(cls, fp):
		vmd = cls()

		with open(fp, "rb") as f:
			vmd._read(f)

		return vmd


	def _read(self, data):
		vers = data.read(30)
		if vers == b'Vocaloid Motion Data 0002\x00\x00\x00\x00\x00':
			self._version = 2

		reg_model_name_len = 20 if self._version == 2 else 10
		self._registered_model_name = _read_name(data.read(reg_model_name_len))

		self._bones = []
		bone_len = struct.unpack("<I", data.read(4))[0]
		for i in range(bone_len):
			self._bones.append(VMD_BoneKeyframe.from_data(data))


		self._morphs = []
		morphs_len = struct.unpack("<I", data.read(4))[0]
		for i in range(morphs_len):
			self._morphs.append(VMD_MorphKeyframe.from_data(data))


		self._cameras = []
		camera_len = struct.unpack("<I", data.read(4))[0]
		for i in range(camera_len):
			self._cameras.append(VMD_CameraKeyframe.from_data(data))


		self._lights = []
		lights_len = struct.unpack("<I", data.read(4))[0]
		for i in range(lights_len):
			self._lights.append(VMD_LightKeyframe.from_data(data))


		self._shadows = []
		shadows_len = struct.unpack("<I", data.read(4))[0]
		for i in range(shadows_len):
			self._shadows.append(VMD_ShadowKeyframe.from_data(data))


		self._iks = []
		if self._version == 2:
			iks_len = struct.unpack("<I", data.read(4))[0]
			for i in range(iks_len):
				self._iks.append(VMD_IKKeyframe.from_data(data))


	def _write(self, data):
		if self._version != 2:
			raise ValueError(f"VMD Version {self._version} is currently unsupported!")

		data.write(b'Vocaloid Motion Data 0002\x00\x00\x00\x00\x00')
		data.write(_write_name(self._registered_model_name, 10 if self._version == 1 else 20))


		# Write Bones
		data.write(struct.pack("<I", len(self._bones)))
		for bone in self._bones:
			bone.write_to_data(data)

		# Write Morphs
		data.write(struct.pack("<I", len(self._morphs)))
		for morph in self._morphs:
			morph.write_to_data(data)

		# Write Cameras
		data.write(struct.pack("<I", len(self._cameras)))
		for camera in self._cameras:
			camera.write_to_data(data)

		# Write Lights
		data.write(struct.pack("<I", len(self._lights)))
		for light in self._lights:
			light.write_to_data(data)

		# Write Shadows
		data.write(struct.pack("<I", len(self._shadows)))
		for shadow in self._shadows:
			shadow.write_to_data(data)

		if self._version == 2:
			# Write IKs
			data.write(struct.pack("<I", len(self._iks)))
			for ik in self._iks:
				ik.write_to_data(data)



	@property
	def registered_model_name(self):
		return self._registered_model_name


	@property
	def version(self) -> int:
		return self._version


	@property
	def bones(self):
		return self._bones


	@property
	def morphs(self):
		return self._morphs


	@property
	def cameras(self):
		return self._cameras


	@property
	def lights(self):
		return self._lights


	@property
	def shadows(self):
		return self._shadows


	@property
	def iks(self):
		return self._iks



	def set_registered_model_name(self, model_name: str):
		enc_model_name = model_name.encode("SJIS")
		limit = 10 if self._version == 1 else 20
		if len(enc_model_name) > limit:
			raise TypeError(f"The bone name must be in the length of {limit}, got '{model_name}' (length: {len(enc_model_name)} in bytes excluding null terminator!)")
		self._registered_model_name = model_name


	def is_newer_version(self):
		return self._version == 2


	def is_camera_motion(self):
		return self._registered_model_name == "カメラ・照明"


	def save(self, fp):
		with open(fp, "wb") as f:
			self._write(f)


	def replace_bone_name(self, old_bone_name: str, new_bone_name: str, replace_bone_keyframes=True, replace_ik_bone_keyframes=True):

		i = 0
		if replace_bone_keyframes:
			for bone in self._bones:
				if bone.registered_bone_name == old_bone_name:
					bone.set_registered_bone_name(new_bone_name)
					i += 1

		if replace_ik_bone_keyframes:
			for ik in self._iks:
				for ik_bone in ik.ik_bones:
					if ik_bone.registered_bone_name == old_bone_name:
						ik_bone.set_registered_bone_name(new_bone_name)
						i += 1

		return i


	def replace_morph_name(self, old_morph_name: str, new_morph_name: str):

		for morph in self._morphs:
			if morph.registered_morph_name == old_morph_name:
				morph.set_registered_morph_name(new_morph_name)
				i += 1

		return i




if __name__ == "__main__":
	import sys
	import os

	def log(s):
		print(f"[VMD] {s}")

	if len(sys.argv) < 2:
		log(f"Usage: 'python \"{sys.argv[0]}\" <file.vmd>'")
		sys.exit(1)

	fp = sys.argv[1]
	if not os.path.exists(fp):
		log(f"[Error]: File '{fp}' doesn't exists!")
		sys.exit(1)

	vmd = VMD.from_file(fp)

	log(f"Version: {vmd.version}")
	if vmd.is_camera_motion():
		log("Camera motion:")
		log(f" - Camera keyframes: {len(vmd.cameras)}")
		log(f" - Light keyframes:  {len(vmd.lights)}")
		log(f" - Shadow keyframes: {len(vmd.shadows)}")
	else:
		log(f"Registered for model: {vmd.registered_model_name}")
		log(f" - Bone keyframes:  {len(vmd.bones)}")
		log(f" - Morph keyframes: {len(vmd.morphs)}")
		log(f" - IK keyframes:    {len(vmd.iks)}")
