def func(key:str, value:int, d:dict = None) -> None:
    if d is None:
        d = {}
    d[key] = value
    print(d)

a = func('a',10)
b = func('b',20)

c = {}
d = func('d',100,c)
