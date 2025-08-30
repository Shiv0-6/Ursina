from ursina import *

app = Ursina()
camera.orthograhic = True
camera.fov = 10


car = Entity(
    model='qaud',
    texture='assets\car',
    collider='box',
    scale=(22,11),
    rotation_z=-90
)

def update():
    car.x -=held_keys['a']*5*time.dt
    car.x +=held_keys['d']*5*time.dt
Sky()    
app.run()

