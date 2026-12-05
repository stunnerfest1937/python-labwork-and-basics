list=[1,2,1,2,1,2,1,2,1,21,2,1,2,1]
sum=0
avg=1
for n in list:
    sum=sum+n
print(sum)
avg=sum/len(list)
print(avg)
x=list.count(1)
print(x)\\


    
for i in range(len(list)):
    if list[i]>avg:
        list.remove(list[i])
        print(list)