num=int(input("enter a number "))
t=num
numLen=0

while t>0:
    numLen=numLen+1
    t=int(t/10)
if numLen>=4:
    numLen=int(numLen/2)
    chk=0
    while num>0:
        rem=num%10
        if chk==numLen:
            midDigit=rem
        elif chk==numLen-1:
            midDigit2=rem
        num=int(num/10)
        chk=chk+1
    prod=midDigit*midDigit2
    print("The product of middle digits is",prod)
    print("The middle digits are",midDigit,"and",midDigit2)
else:
    print("The number does not have an even number of digits")