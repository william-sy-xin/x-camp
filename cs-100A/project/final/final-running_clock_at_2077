import turtle as t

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
    t.circle(-200, extent = 20)
    t.pd()

    for c in range(1, 19):
        angle = c * (360 / 18)
        t.pu()
        t.goto(0, 0)
        t.seth(90 - angle)
        
        # Number placement
        t.goto(0, 0)
        t.fd(180)
        t.seth(0)
        t.write(str(c), align="center", font=style)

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
    
current_seconds = 0
    
def tic_toc():
    global current_seconds
    current_seconds = current_seconds+20 # run faster to show the hands.
    
    total_minutes = current_seconds // 60
    sec = current_seconds % 60
    
    total_hours = total_minutes // 120
    m = total_minutes % 120
    
    hr = total_hours % 36
    hr_dial = total_hours % 18
    
    m_fraction = m + (sec / 60)
    m_angle = m_fraction * (360 / 120)
    
    # Hour hand: 360 degrees across 18 marks (advances 1 mark per 120 minutes)
    h_fraction = hr_dial + (m_fraction / 120)
    h_angle = h_fraction * (360 / 18)
    
    # Second hand: 360 degrees across 60 seconds
    s_angle = sec * (360 / 60)
    
    
    update_hands(sec_hand_stuff, s_angle)
    update_hands(min_hand_stuff, m_angle)
    update_hands(hour_hand_stuff, h_angle)
    s.update()  
    s.ontimer(tic_toc, 100)
    
plot_clock_plate()
tic_toc()

s.mainloop()
