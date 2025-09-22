import turtle as a
import random
c=2**(1/2)
a.tracer(0,0)
def dragon(paso, lado, orientacion):
    if paso==0:
        a.color(random.uniform(0,1),random.uniform(0,1) ,random.uniform(0,1) )
        a.forward(lado)
        return
    if orientacion==1:
        a.left(45)
        dragon(paso-1,lado/c,1)
        a.right(90)
        dragon(paso-1,lado/c,0)
        a.left(45)
    else:
        a.right(45)
        dragon(paso-1,lado/c,1)
        a.left(90)
        dragon(paso-1,lado/c,0)
        a.right(45)

    


dragon(11,300,1)
a.update()
a.speed(0)
a.done()