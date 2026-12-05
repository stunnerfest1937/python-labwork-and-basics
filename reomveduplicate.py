list1=[1,2,3,4,5,6,7,8,9,10,2,3,2,3,45,]
rlist2=[]
for i in list1:
    if i not in rlist2:
        rlist2.append(i)
print(list1)
print(rlist2)