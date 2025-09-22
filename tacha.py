import turtle as t
t.speed(0)
t.tracer(0,0)
def cuad(l, x, y,p=1):
    if p==0:
        return
    t.teleport(x, y)
    t.begin_fill()
    for _ in range (4):
        t.forward(l)
        t.left(90)
    t.end_fill()
    cuad(l, x+l, y+l,p-1)
    cuad(l, x-l, y-l,p-1)
    cuad(l, x+l, y-l,p-1)
    cuad(l, x-l, y+l,p-1)
def frac(n, l, x, y):
    if n == 0:
        cuad(l, x, y)
        return
    l /= 3 
    frac(n - 1, l, x, y)
    frac(n - 1, l, x+l, y+l) 
    frac(n - 1, l, x-l, y-l)
    frac(n - 1, l, x-l, y+l) 
    frac(n - 1, l, x+l, y-l) 
frac(3, 500, 0, 0)
t.mainloop()
t.done()


