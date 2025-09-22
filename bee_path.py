import turtle

c=0.5
turtle.tracer(0)
def hex(lado, paso, dir, xd):
    turtle.speed(0)
    if paso==0:
        return
    else :
        if dir==1:
            for i in range (1,xd+1):
                hex(lado*c, paso-1,0, xd)
                #turtle.pensize(paso*4)
                turtle.forward(lado)
                turtle.right(360/xd)
        else: 
            for i in range (1,xd+1):
                #turtle.pensize(paso*4)
                turtle.forward(lado*(1-c))
                hex(lado*c, paso-1,1, xd)
                turtle.forward(lado*c)
                turtle.left(360/xd)


turtle.speed(10)
turtle.teleport(-40,80)
turtle.update()
hex(100,6,1, 6)

turtle.done()