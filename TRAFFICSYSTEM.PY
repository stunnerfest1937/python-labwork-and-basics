import random

vehicles_list = []
for i in range(1, 25):
    a = random.randint(1, 100)
    vehicles_list.append(a)
print(vehicles_list)

wheels_byhour = []
for i in range(len(vehicles_list)):
    hourly_wheels = []
    for wheels in range(vehicles_list[i]):
        b = random.choice([2, 4])
        hourly_wheels.append(b)
    wheels_byhour.append(hourly_wheels)
    print("no of wheels in hourly_wheels:", hourly_wheels)

speeds_byhour = []
for c in range(len(vehicles_list)):
    speeds = []
    for speeds1 in range(vehicles_list[c]):
        d = random.randint(20, 100)
        speeds.append(d)
    speeds_byhour.append(speeds)
    print("no of speeds in speeds_byhour:", speeds)
routes_byhour = []
for e in range(len(vehicles_list)):
    routes=[]
    for routes1 in range(vehicles_list[e]):
        f = random.randint(1, 10)
        routes.append(f)
    routes_byhour.append(routes)
    print("no of routes in routes_byhour:", routes)
distances_byhour = []
for g in range(len(vehicles_list)):
    distannces=[]
    for distances1 in range(vehicles_list[g]):
        h = random.randint(1, 100)
        distannces.append(h)
    distances_byhour.append(distannces)
    print("no of distances in distances_byhour:", distannces)
fuel_byhour = []
for j in range(len(vehicles_list)):
    fuel=[]
    for fuel1 in range(vehicles_list[j]):
        k = random.uniform(1, 20)
        fuel.append(k)
    fuel_byhour.append(fuel)
    print("no of fuel in fuel_byhour:", fuel)
times_byhour = []
for l in range(len(vehicles_list)):
    times=[]
    for times1 in range(vehicles_list[l]):
        m = distances_byhour[l][times1]/speeds_byhour[l][times1]
        times.append(m)
    times_byhour.append(times)
    print("no of times in times_byhour:", times)