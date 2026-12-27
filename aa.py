i=10000
for x in range(1,i+1,1):
    if(x%2==1 and x%3==1 and x%4==1 and x%5==1 and x%6==1 and x%7==0):
        print(x)
        break
