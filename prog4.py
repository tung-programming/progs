def hillclimbing(f,x):
    step=0.01

    for _ in range(1000):
        if f(x+step)>f(x) and f(x+step)>=f(x-step):
            x+=step
        elif f(x-step)>f(x):
            x-=step
        else:
            break
    return x,f(x)
while True:
    try:
        f=eval("lambda x:" + input("Enter a function:"))
        f(0)
        break
    except:
        print("Enter a valid function")


x=float(input("Enter a starting point:"))

a,b=hillclimbing(f,x)
print("Maximum value at :", a)
print("Maximum value:", b)