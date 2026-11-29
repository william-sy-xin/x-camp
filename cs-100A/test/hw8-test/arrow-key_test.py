import turtle as t

distance = 25
t.speed(0)
t.width(5)
def up():
    t.speed(0)
    t.seth(90)

    t.fd(distance)

def down():
    t.speed(0)

    t.seth(270)

    t.fd(distance)

def left():
    t.speed(0)

    t.seth(180)

    t.fd(distance)

def right():
    t.speed(0)

    t.seth(0)

    t.fd(distance)

def flower():
    t.speed(0)

    t.seth(0)

    for i in range(5):
        t.pencolor("red")
        t.fillcolor("yellow")
        t.begin_fill()
        t.circle(20)
        t.lt(72)
        t.end_fill()
        
def create_flower():
    t.speed(0)
    flower()

def color_red():
    t.pencolor("red")

def color_orange():
    t.pencolor("orange")

def color_yellow():
    t.pencolor("yellow")
    
def color_green():
    t.pencolor("green")

def color_blue():
    t.pencolor("blue")

def color_indigo():
    t.pencolor("indigo")
    
def color_violet():
    t.pencolor("violet")



t.onkeypress(up, 'w')

t.onkeypress(down, 's')

t.onkeypress(left, 'a')

t.onkeypress(right, 'd')

t.onkeypress(create_flower, 'e')

t.onkeypress(t.pu, 'Up')

t.onkeypress(t.pd, 'Down')

t.onkeypress(color_red, 'q')

t.onkeypress(color_orange, 'r')

t.onkeypress(color_yellow, 't')

t.onkeypress(color_green, 'f')

t.onkeypress(color_blue, 'z')

t.onkeypress(color_indigo, 'x')

t.onkeypress(color_violet, 'c')

t.listen()