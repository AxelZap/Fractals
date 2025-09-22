import turtle

def draw_branch(length, t):
    if length < 10:
        return
    
    t.forward(length)
    t.left(30)
    draw_branch(length - 15, t)
    t.right(60)
    draw_branch(length - 15, t)
    t.left(30)
    t.backward(length)

# Configuración de la tortuga
t = turtle.Turtle()
t.speed(0)
t.left(90)
t.up()
t.goto(0, -200)
t.down()

# Dibujar el árbol
draw_branch(100, t)

turtle.done()
