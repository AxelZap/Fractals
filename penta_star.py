import turtle as t 
t.penup()
t.speed(2)
t.teleport(0,300)
t.tracer(0,0)
def estr(l):
    t.pendown()
    for i in range (5):
        t.fd(l)
        t.right(144)
    t.penup()
    
    
def frac(n,l):
    if n == 0:
        estr(l)
        return
    frac(n - 1, l/2.6)
    t.right(36)
    t.fd(l/2.6)
    t.left(36)
    frac(n - 1, l/2.6)
    t.right(36)
    t.fd(l/2.6 * (0.382))
    t.right(72)
    t.fd(2*(l/2.6 * (0.382)))
    t.right(72)
    t.fd(l/2.6 * (0.382))
    t.seth(0)
    frac(n - 1, l/2.6)
    t.bk(l/2.6)
    frac(n - 1, l/2.6)
    t.fd(l/2.6 * (0.382))
    t.left(72)
    t.fd(l/2.6 * (0.382))
    t.left(72)
    t.fd(l/2.6)
    t.seth(0)
    frac(n - 1, l/2.6)
    t.fd(l/2.6)
    t.left(72)
    t.fd(l/2.6 * (0.382))
    t.left(72)
    t.fd(l/2.6 * (0.382))
    t.right(144)
    
frac(3, 500)
t.update()
t.done()