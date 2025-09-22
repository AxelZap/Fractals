import turtle as t
t.speed(0)
t.tracer(0,0)
def tacha(l,x,y):
    t.teleport(x,y)
    t.color("blue")
    t.begin_fill()
    for _ in range(4):
        t.forward(l)
        t.right(90)
        t.forward(l)
        t.left(90)
        t.forward(l)
        t.left(90)
    t.end_fill()
def frac(n,l,x,y):
    if n==-1:
        tacha(l,x,y)
        return
    l/=3
    frac(n-1,l,x,y)
    frac(n-1,l,x,y+l*3)
    frac(n-1,l,x,y-l*3)
    frac(n-1,l,x+l*3,y)
    frac(n-1,l,x-l*3,y)
    

t.update()
frac(6,600,0,0)
t.done()
