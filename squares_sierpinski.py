import turtle as t
screen = t.Screen()
t.speed(0)
def rectangulo(l,x,y):
    t.teleport(x-l/2,y+l/2)
    t.begin_fill()
    for i in range(4):
        t.forward(l)
        t.right(90)
    t.end_fill()
def carpeta(n,l,x,y):
    if n==0:
        return
    
    rectangulo(l,x,y)
    carpeta(n-1,l/3,x-l,y+l)
    carpeta(n-1,l/3,x,y+l)
    carpeta(n-1,l/3,x+l,y+l)
    carpeta(n-1,l/3,x+l,y)
    carpeta(n-1,l/3,x+l,y-l)
    carpeta(n-1,l/3,x,y-l)
    carpeta(n-1,l/3,x-l,y-l)
    carpeta(n-1,l/3,x-l,y)
    
carpeta(3, 200, 0, 0)
    
t.mainloop()   
t.done