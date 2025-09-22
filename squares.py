import turtle as t

t.speed(0)
t.tracer(0,0)
def cuad(l,x,y):
    t.teleport(x,y)
    for _ in range(4):
        t.fd(l)
        t.right(90)
def carpeta(n, l,x,y):
    if n == 0:
        return
    
    carpeta(n-1, l/2,x+l*.75,y+l/4)
    carpeta(n-1, l/2,x-l/4,y+l/4)
    carpeta(n-1, l/2,x-l/4,y-l*.75)
    carpeta(n-1, l/2,x+l*.75,y-l*.75)
    t.fillcolor("white")
    t.begin_fill()
    cuad(l,x,y)
    t.end_fill()
    
carpeta(7,400,-100,200)

t.update()
t.done()
