n = int (input("enter the number: "))
num = n
order = len(str(n))
sum = 0
while n>0:

    sum += (n%10) ** order
    n//=10

if num == sum :
    print("armstrong")
else:
    print("not")
