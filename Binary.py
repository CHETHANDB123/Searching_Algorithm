a=[10,20,30,40,50,60,70,80,90,100]
x=50
count=0
i=0
j=len(a)-1
while i<=j:
    mid=(i+j)//2
    if(x==a[mid]):
        count=count+1
        break
    elif(x>a[mid]):
        i=mid+1
    elif(x<a[mid]):
        j=mid-1
if count==0:
    print("Not Found")
else:
    print("Found")