import turtle as t
screen = t.Screen()
t.speed(0)
c=2.3
def circulo(x,y,r,o):
    if o==1:
        t.teleport(x-r/2,y-r/2)
        t.circle(r)
        t.teleport(x+r/2,y-r/2)
        t.circle(r)
    else:
        t.teleport(x,y)
        t.circle(r)
        t.teleport(x,y-r)
        t.circle(r)

def frac(n,x,y,r,o):
    if n == 0:
        return
    circulo(x,y,r,o)
    frac(n-1,x,y+r/4,r/c,1-o)
    

frac(6,0,0,150,1)

t.done()    

