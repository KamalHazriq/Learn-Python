row=11
col=14
for i in range(row):
    if(i==5):
        for j in range(col):
                if((j+1)%5==0):
                    print("=", end="=+=")
                else:
                    print("=", end="=")
        print("=")
    else:
        if(i%2==0):
            for j in range(col):
                if((j+1)%5==0):
                    print("*", end=" H ")
                else:
                    print("*", end="|")
        else:
            for j in range(col):
                if((j+1)%5==0):
                    print("*", end=" H ")
                else:
                    print("*", end="*")
        print("*")
