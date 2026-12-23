def sign(num):
    if num > 0 :
        return "positive"
    elif num < 0 : 
        return "negative"
    else:
        return 'zero'

for x in [-1,0,1]:
    print(sign(x))