"""
Blue LEGO Birthday Cake
Run with: python -m pip install ursina
          python main.py
"""
from ursina import *

app = Ursina()
window.title = "A Birthday Just for You"
window.borderless = False
window.exit_button.visible = True
window.fps_counter.enabled = True

# Soft sky and a simple display floor
Sky(color=color.rgb(185, 220, 255))
ground = Entity(
    model="cube", scale=(30, 0.5, 30), position=(0, -0.35, 0),
    color=color.rgb(225, 239, 255), collider="box"
)

# Cake tiers: made from block-like LEGO pieces
blue = color.rgb(91, 166, 235)
light_blue = color.rgb(151, 205, 250)
white = color.rgb(245, 250, 255)
dark_blue = color.rgb(45, 112, 190)

def block(position, scale, tint, parent=scene):
    return Entity(
        model="cube", position=position, scale=scale,
        color=tint, parent=parent, collider="box"
    )

# Main two-tier cake
block((0, 1.0, 0), (5.0, 1.8, 4.0), blue)
block((0, 2.15, 0), (5.15, 0.22, 4.15), white)
block((0, 2.95, 0), (3.35, 1.45, 2.7), light_blue)
block((0, 3.72, 0), (3.48, 0.2, 2.82), white)

# LEGO studs around the lower and upper tiers
for x in (-1.8, -0.6, 0.6, 1.8):
    for z in (-1.35, 0.0, 1.35):
        block((x, 1.94, z), (0.34, 0.12, 0.34), light_blue)
for x in (-1.05, 0, 1.05):
    for z in (-0.85, 0.85):
        block((x, 3.84, z), (0.3, 0.12, 0.3), blue)

# Candles with small glowing flames
for x in (-0.95, 0, 0.95):
    block((x, 4.35, 0), (0.18, 0.9, 0.18), white)
    Entity(
        model="sphere", position=(x, 4.88, 0), scale=0.22,
        color=color.rgb(255, 190, 70)
    )

# Decorative LEGO-like bricks around the cake
decorations = [
    (-2.65, 0.25, 0, dark_blue), (2.65, 0.25, 0, light_blue),
    (0, 0.25, 2.15, white), (0, 0.25, -2.15, dark_blue),
    (-1.8, 3.0, -1.55, white), (1.8, 3.0, -1.55, blue),
]
for x, y, z, tint in decorations:
    block((x, y, z), (0.55, 0.45, 0.55), tint)

# A clear birthday message above the cake
Text(
    text="HAPPY BIRTHDAY",
    position=(-0.34, 0.42),
    origin=(0, 0),
    scale=2.0,
    color=color.rgb(35, 88, 150),
    background=True
)

# Lighting and camera: explicitly aim at the center of the cake.
AmbientLight(color=color.rgba(190, 190, 190, 255))
DirectionalLight(rotation=(45, -45, 0), color=color.rgba(255, 255, 255, 255))

editor_camera = EditorCamera(
    rotation_speed=120,
    pan_speed=8,
    move_speed=8,
)
camera.position = (8, 7, -11)
camera.look_at(Vec3(0, 2.2, 0))
camera.fov = 60

# Controls hint
Text(
    "Mouse: rotate view  |  Scroll: zoom  |  WASD: move camera",
    position=(-0.86, -0.46), scale=0.8,
    color=color.rgb(40, 75, 110)
)

app.run()
