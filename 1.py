from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
app = Ursina()


grass_texture = 'grass'
stone_texture = 'stone'
sky_texture = 'sky_default'
arm_texture = 'brick'

# Create a Sky entity
#  class Sky(Entity):
    # def __init__(self):
        # super().__init__(
            # parent=scene,
            # model='sphere',
            # texture=sky_texture,
            # scale=150,
            # double_sided=True
        # )

class Ground(Entity):
    def __init__(self):
        super().__init__(
            parent=scene,
            model='plane',
            texture=grass_texture,
            collider='box',
            scale=(100, 1, 100)
        )

def create_boxes():
    for x in range(-5, 5):
        for z in range(-5, 5):
            if (x, z) != (0, 0):  # Skip the center
                box = Entity(
                    model='cube',
                    texture=stone_texture,
                    collider='box',
                    position=(x * 3, 1, z * 3),
                    scale=(1, 1, 1)
                )

# Create the player's arm (as an additional asset)
# class Arm(Entity):
    # def __init__(self):
        # super().__init__(
            # parent=camera.ui,
            # model='cube',
            # texture=arm_texture,
            # scale=(0.2, 0.2, 0.5),
            # position=(0.6, -0.6)
        # )

# Set up the game environment
ground = Ground()
sky = Sky()
create_boxes()

# Add a first-person controller for the player
player = FirstPersonController()

# Add the arm as an asset
# player_arm = Arm()

# Add a simple update function for game logic
#  def update():
    # Logic for interacting with objects can go here
    # if held_keys['left mouse']:
        # print("Left mouse clicked!")
app.run()
