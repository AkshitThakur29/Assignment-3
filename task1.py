num= int(input("enter the number:"))

# factorial using loop 

# def factorial(num):
#     fact =1 
#     for i in range(1,num+1):
#         fact*=i
#         i+=1
#     print(f"the factorial of {num} is {fact}")

# factorial(num)

# factorial using recursion

def fact(num):
    if num == 1:
        return 1
    else:
        return(num*fact(num-1))


print(f"the factorial of number is {fact(num)}")


