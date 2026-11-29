import turtle as t
t.width(2)
t.fillcolor("red")
t.begin_fill()
for y in range(4):
    # big triangle
    t.fd(100)
    t.lt(90)
    t.fd(100)
    t.lt(135)
    t.fd(140)

    # small triangle
    t.lt(135)
    t.pu()
    t.fd(100)
    t.pd()
    t.rt(135)
    t.fd(72)
    t.rt(90)
    t.fd(72)

    # change the pointer direction
    t.lt(135)

# filling the color in the end.
t.end_fill()
