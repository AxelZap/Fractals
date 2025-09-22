import turtle as t
t.left(30)
def estrella(n,l):
    if n==0:return
    for _ in range(5):t.fd(l),t.left(144)
    t.fd(l*.382)
    t.left(36)
    estrella(n-1,l*.382)
estrella(3,300)
t.done()