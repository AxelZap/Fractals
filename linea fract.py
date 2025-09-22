import turtle as t

screen = t.Screen()
t.speed(0)

def linea(l,x,y):
    t.teleport(x,y)
    t.forward(l)
      
def frac(n, l,x,y):
    if n == 0:
        linea(l,x,y)
        return
    frac(n-1, l, x, y)
    frac(n-1, l/3,x,y-10)
    frac(n-1, l/3,x+(l/3)*2,y-10)

    

frac(4, 500,0,0)

t.done()