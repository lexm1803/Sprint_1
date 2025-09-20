the_times = '1h 45m,360s,25m,30m 120s,2h 60s'
total = 0
for time in the_times.split(','):
    for t in time.split():
        if t[-1] == 'h':
            number = t.replace('h','')
            minutes = int(number)*60
            total = total + minutes
        if t[-1] == 'm':
            number = t.replace('m','')
            minutes = int(number)
            total = total + minutes
        if t[-1] == 's':
            number = t.replace('s','')
            minutes = int(number)//60
            total = total + minutes 
print(total)