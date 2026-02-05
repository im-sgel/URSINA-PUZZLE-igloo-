from ursina import *
app = Ursina()
camera.orthographic=True
camera.fov=10
piece = Entity(
    model='quad',
    scale=(1,1),
    color=color.blue,
    position=(0,0)
)
piece.collider='box'
def input(key):
    if key =='left mouse down':
        if mouse.hovered_entity == piece:
            print("piece cliquée")
    #if key=='left mouse up':

solution = [(-1,1), (1,1), (-1,-1), (1,-1)]
"""
for s in solution:
    Piece(
        position=(random.uniform(-3,3), random.uniform(-3,3)),
        solution=s,
        color=color.random_color()
    )
"""

#CHRONOMETRE
temps_restant=180
temps_texte = Text(
    text=f"Temps: {temps_restant}",
    position=(-0.75,0.45),
    scale=2,
    color=color.white
)

def update ():
    global temps_restant
    temps_restant -= time.dt
    if temps_restant < 0:
        temps_restant = 0
    temps_texte.text = f"Temps: {int(temps_restant)}"
    if temps_restant == 0:
        temps_texte.text = "Temps écoulé!"

app.run()