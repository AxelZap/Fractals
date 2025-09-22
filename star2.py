import turtle as t

t.tracer(0,0)

screen = t.Screen()
t.speed(0)
t.left(70) 

def estrella(l):
   for _ in range(5):  
        t.forward(l)  
        t.right(144)   

def frac(n, l):
    if n == 0:
        return
    estrella(l)
    t.fd(l*.382)
    t.right(36)
    frac(n-1, l*.382)


frac(9, 400)

t.done()