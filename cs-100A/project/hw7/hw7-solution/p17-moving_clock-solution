import turtle as t
import time

style = ('Courier', 30,'italic')

s = t.Screen()
s.setup(600,600)
s.tracer(0)
t.ht()
t.speed(0)

def plot_clock_hands(name,length,color):
    hand = t.Turtle()
    hand.ht()
    hand.speed(0)
    hand.shape("blank")
    return hand, length, color

sec_hand_stuff = plot_clock_hands("second", 180, "red")
min_hand_stuff = plot_clock_hands("minute", 150, "black")
hour_hand_stuff = plot_clock_hands("hour" ,100, "black")

def plot_clock_plate():
    t.pu()
    t.goto(0,200) 
    t.pd()
    
    t.pu()
    t.circle(-200, extent = 30)
    t.pd()

    for c in range(1,13):
        t.write(c,font = style)
        t.pu()
        t.circle(-200, extent = 30)
        t.pd()

def update_hands(hand_stuff, angle):
    hand,length,color = hand_stuff
    
    hand.clear()
    
    hand.pu()
    hand.goto(0,0)
    hand.color(color)
    
    turtle_angle = 90 - angle
    hand.seth(turtle_angle)
    hand.pd()
    
    hand.fd(length)
    
def tic_toc():
    local_time = time.localtime()
    hr = local_time.tm_hour % 12
    m = local_time.tm_min
    sec = local_time.tm_sec
    s_angle = sec*(360/60)
    m_angle = m * (360/60) + sec * (360/60/60) 
    h_angle = hr * (360/12) + m * (360/12/60) + sec * (360/12/60/60) 
    update_hands(sec_hand_stuff, s_angle)
    update_hands(min_hand_stuff, m_angle)
    update_hands(hour_hand_stuff, h_angle)
    s.update()  
    s.ontimer(tic_toc, 100)
    
plot_clock_plate()
tic_toc()

s.mainloop()