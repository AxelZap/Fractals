import turtle as t
t.speed(0)
def tri(l, x, y):
    t.color("black", "blue")
    t.teleport(x,y)
    t.begin_fill()
    for _ in range(3):
        t.fd(l)
        t.left(120)
    t.end_fill()
def frac(n, l, x, y):
    if n == 0:
        tri(l, x, y)
        return
    l /= 2
    frac(n-1, l, x, y)
    frac(n-1, l, x + l, y)
    frac(n-1, l, x + l/2, y + (l * (3 ** 0.5) / 2))
frac(4, 300, -150, -150)
t.done()
