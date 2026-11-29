x,n= map( int,input().split(" "))

dist = 0
new_week_day = 0
morning_dist = 150
afternoon_dist = 100

daily_dist = morning_dist+afternoon_dist

# if x >= 7 or x <= 0:
#     return("error, wrong weekday numbers.")
    
if x > 5:
    new_week_day = n - (8-x)
    if new_week_day > 7:
        week_num = new_week_day // 7
        day_leftover = new_week_day % 7
        dist = daily_dist*(week_num*5) + daily_dist*day_leftover
    else:
        if new_week_day > 5:
            dist = daily_dist * 5;
        else:
            dist = daily_dist * new_week_day
else:
    partial_week_day = 6-x
    dist_part = daily_dist*(6-x)
    
    new_week_day = n - (8-x)
    if new_week_day > 7:
        week_num = new_week_day // 7
        day_leftover = new_week_day % 7
        dist = daily_dist*(week_num*5) + daily_dist*day_leftover
    else:
        if new_week_day > 5:
            dist = daily_dist * 5;
        else:
            dist = daily_dist * new_week_day
    dist = dist_part + dist
    
print(dist)
            