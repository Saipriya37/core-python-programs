def fun1(s):
    def fun2():
        return 'How r u '
    result= fun2()+s
    return result
print(fun1("hellooooo"))
