from ursina import*
from ursina.prefabs.first_person_controller import FirstPersonController
app=Ursina()
player= FirstPersonController()
ground=Entity(
    model="plane",
    texture="Grass",
    collider='mesh',
    scale=(120,1,100),
)

app.run()

