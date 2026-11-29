import turtle as t
t.speed(0)
t.pencolor("yellow")
t.fillcolor("red")


def plot_petal(side_len):
    t.lt(120)
    for i in range(3):
        t.fd(side_len)
        t.rt(120)


def plot_flower(petal_num, side_len):
    t.begin_fill()
    petal_gap = (360-60*petal_num)/petal_num
    for i in range(petal_num):
        plot_petal(side_len)
        t.lt(180-petal_gap)
    t.end_fill()


for j in range(10):
    t.rt(16)
    plot_flower(5, 20)
    t.rt(20)
    t.fd(80)
t.ht()
