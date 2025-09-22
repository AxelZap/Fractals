import turtle as t

t.speed(0)
t.tracer(0,0)
t.left(90)
def cuad(l,x,y):
    t.teleport(x,y)
    t.fd(l)
    t.right(90)
    t.fd(l)
    t.backward(l*2)
    t.fd(l)
    t.right(90)
    t.fd(l*2)
    t.left(90)
    t.fd(l)
    t.backward(l*2)
    t.fd(l)
    t.left(90)
def carpeta(n, l,x,y):
    if n == -1:
        return
    cuad(l,x,y)
    carpeta(n-1, l/2,x+l,y-l)
    carpeta(n-1, l/2,x-l,y-l)
    carpeta(n-1, l/2,x+l,y+l)
    carpeta(n-1, l/2,x-l,y+l)
    
carpeta(4,200,0,0)
t.update()
t.done()
