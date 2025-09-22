import turtle as t
import math as m
screen = t.Screen()
t.speed(0)
t.tracer(0,0)

def cuad(l):
    t.begin_fill()
    for _ in range (4):
        t.fd(l)
        t.left(90)
    t.end_fill()
    return
def frac(n,l, x,y, m2,n2):
    if n==0 or (abs(x-y)>2 and m2 and n2)  :
        return
    
    cuad(l)
    t.left(90)
    t.fd(l)
    t.right(45)
    frac(n-1,l/m.sqrt(2), x+1,0,m2+1,n2)
    if(n==1):
        t.penup()
    t.fd(l/m.sqrt(2))
    t.pendown()
    t.right(90)
    frac(n-1,l/m.sqrt(2),0,y+1, m2 , n2+1)
    t.left(90)
    if(n==1):
        t.penup()
    t.backward(l/m.sqrt(2))
    t.pendown()
    t.left(45)
    t.backward(l)
    t.right(90)

t.teleport(-100,0)
frac(7,100,0,0,0,0)
t.teleport(0,0)
frac(12,-100,0,0,0,0)
t.update()
t.done()