#Sum of whole numbers
n=int(input("Enter a number whose sum you want to find:"))
Sum=0
for i in range(1,n+1):
    Sum=Sum+i
    print("Sum ",i,"=",Sum)
    
    