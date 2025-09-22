import turtle as t

t.tracer(0,0)

screen = t.Screen()
t.speed(0)
t.left(90)
def circulo(l,x,y,r):
    t.teleport(x,y)
    t.circle(r,180)
def frac(n, l,x,y,r):
    if n == 0:
        return
    circulo(l,x,y,r)
    t.left(180)
    frac(n-1, l/2,x+r/2,y-r/2,r/2)
    t.left(180)
    frac(n-1, l/2,x-r-(r/2),y-r/2,r/2)

    

frac(8, 50000000000000000,0,0,50)

t.done()