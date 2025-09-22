import turtle as t
import math
t.speed(0)
t.teleport(0,-300)
def cuad(l):
    for _ in range(4):
        t.fd(l)
        t.left(90)
def frac(n,l):
    if n==0:
        return
    cuad(l)
    t.fd(l*.10)
    a=((l*.90)**2+(l*.10)**2)**.5
    t.left(6.1)
    frac(n-1,a)
frac(60,800)
t.done()