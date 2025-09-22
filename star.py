import turtle as t
screen = t.Screen()
t.tracer(0,0)

t.speed(0)
t.left(90)
t.color("orange")
def arbol(l):
    if l<5:
        t.color("blue")
    t.fd(l)
    t.left(72)
    t.fd(l)
    t.backward(l)
    t.right(72)
    t.fd(l)
    t.backward(l)
    t.right(72)
    t.fd(l)
    t.backward(l)
    t.left(72)
    t.backward(l)

def frac(l,n):
    if n==0:
        return
    arbol(l)
    t.fd(l)
    t.left(72)
    frac(l*(2/5),n-1)
    t.right(72)
    frac(l*(3/5),n  -1)
    t.right(72)
    frac(l*(2/5),n-1)
    t.left(72)
    t.backward(l)


frac(100,7)
t.right(72)
frac(100,7)
t.right(72)
frac(100,7)
t.right(72)
frac(100,7)
t.right(72)
frac(100,7)
t.right(72)

t.update()
t.done()