import turtle as t

t.speed(0)
t.left(22.5)
t.tracer(0)

def oct(l):
    t.color("blue")
    for _ in range(8):
        t.fd(l)
        t.left(45)

def frac(n, l):
    if n == 0:
        oct(l)
        return
    for _ in range(8):   
        frac(n-1, l * 0.7)
        t.fd(l)
        t.right(135)

frac(2, 50)

t.update()
t.done()
