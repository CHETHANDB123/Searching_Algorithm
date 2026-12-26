a=[37,22,10,32,9,7]
for i in range(0,len(a)-1+1,1):
    for j in range(i+1,len(a)-1+1,1):
        if a[i]>a[j]:
            a[i],a[j]=a[j],a[i]
print(a)