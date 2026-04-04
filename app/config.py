WINDOW_TITLE = "Rotating Unit Cube"
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

FOV = 45.0
NEAR_CLIP = 0.1
FAR_CLIP = 100.0

TARGET_FPS = 60
ROTATION_SPEED_DEG = 45.0

from pathlib import Path
_ROOT = Path(__file__).parent.parent
SHADER_DIR = _ROOT / "shaders"
ASSET_DIR = _ROOT / "assets"

CAMERA_DISTANCE = 4.0

MODE_NAMES = [
    "None", "X", "Y", "Z", "XY", "XZ", "YZ", "XYZ",
]

MODE_AXES = {
    0: (),
    1: ("x",),
    2: ("y",),
    3: ("z",),
    4: ("x", "y"),
    5: ("x", "z"),
    6: ("y", "z"),
    7: ("x", "y", "z"),
}

FACE_COLORS = {
    "+x": (1.0, 0.0, 0.0),
    "-x": (0.55, 0.0, 0.0),
    "+y": (0.0, 1.0, 0.0),
    "-y": (0.0, 0.55, 0.0),
    "+z": (0.0, 0.0, 1.0),
    "-z": (0.0, 0.0, 0.55),
}