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
    
    cuad(l,x,y)
    carpeta(n-1, l/2,x+l,y-l/2)
    carpeta(n-1, l/2,x-l/2,y-l/2)
    
carpeta(6,400,-100,200)
t.update()
t.done()
