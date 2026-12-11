import random

vehicles_list = []
for i in range(1, 25):
    a = random.randint(1, 100)
    vehicles_list.append(a)
print(vehicles_list)

master1 = []
for i in range(len(vehicles_list)):
    hourly_wheels = []
    for wheels in range(vehicles_list[i]):
        b = random.choice([2, 4])
        hourly_wheels.append(b)
    master1.append(hourly_wheels)
    print(hourly_wheels)

master2 = []
for c in range(len(vehicles_list)):
    speeds = []
    for speeds1 in range(vehicles_list[c]):
        d = random.randint(20, 100)
        speeds.append(d)
    master2.append(speeds)
    print(speeds)