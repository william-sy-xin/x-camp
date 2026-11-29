import turtle as t
t.bgcolor("grey")
t.pencolor("white")
t.speed(0)

t.goto(200,0)


for i in range(3):
    if  t.fillcolor("green"):
        continue
    t.begin_fill()
    if  t.fillcolor("salmon"):
        break
    t.begin_fill()
    t.pu()
    t.goto(200,i*30)
    t.pd()
    t.circle(150-i*30,extent = 180)
    t.fd(400)
    t.circle(150-i*30,extent = 180)
    t.fd(400)
    t.end_fill()
t.fillcolor("green")
t.begin_fill()
t.pu()
t.goto(200,i*30)
t.pd()
t.circle(150-i*30,extent = 180)
t.fd(400)
t.circle(150-i*30,extent = 180)
t.fd(400)
t.end_fill()
    
t.lt(90)
t.fd(180)
t.bk(36)
t.lt(90)
t.fd(36*1.5)
t.lt(90)
t.fd(36*3)
t.lt(90)
t.fd(36*1.5)

t.lt(90)
t.fd(36)

t.lt(90)
t.fd(27)
t.rt(90)
t.fd(36)
t.rt(90)
t.fd(27)

t.pu()
t.bk(36*1.5)
t.pd()
t.rt(90)
t.bk(10)
t.seth(180)

t.circle(36*0.75,extent = 180)


t.pu()
t.goto(0,60)
t.pd()
t.seth(90)
t.fd(180)
t.bk(40)
t.lt(90)
t.circle(54)

t.pu()
t.goto(-200,60)
t.pd()

t.seth(180)
t.rt(90)
t.fd(180)
t.bk(36)
t.rt(90)
t.fd(36*1.5)
t.rt(90)
t.fd(36*3)
t.rt(90)
t.fd(36*1.5)

t.rt(90)
t.fd(36)

t.rt(90)
t.fd(27)
t.lt(90)
t.fd(36)
t.lt(90)
t.fd(27)

t.pu()
t.bk(36*1.5)
t.pd()
t.lt(90)
t.bk(10)
t.seth(180)

t.circle(36*0.75,extent = -180)

t.ht()
