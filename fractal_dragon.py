import turtle

tortuga = turtle.Turtle()
turtle.tracer(0)  

def dragon_curve(tortuga, orden, longitud):
    if orden == 0:
        tortuga.forward(longitud)
    else:
        tortuga.left(45)
        dragon_curve(tortuga, orden - 1, longitud)
        tortuga.right(90)
        dragon_curve(tortuga, orden - 1, longitud)
        tortuga.left(45)

tortuga.penup()
tortuga.setpos(-200, 0)
tortuga.pendown()

dragon_curve(tortuga, 12, 5)

turtle.update() 
turtle.done()
