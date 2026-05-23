def fun(n):
    reverse_no=0
    while n>0:
        digit=n%10
        reverse_no=reverse_no*10+digit
        n=n//10
    return reverse_no
print(fun(567))