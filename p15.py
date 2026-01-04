numbers: list[int | str] = [0,1,2,3,4,5,6,7,8,9]
print(numbers)

print(numbers[2:7])
numbers[2:7] = ['A','B']
print(numbers)

print(f"{'-'*80}")

def add_to_list(item: str, target:list[str] = [])->list[str]:
    target.append(item)
    return target

def add_to_list2(item:str, target: list[str] | None = None) -> list[str]:
    if target is None:
        target = []
    target.append(item)
    return target

l1:list[str] = add_to_list('Bob')
add_to_list('James', l1)
print(l1)

l2 :list[str]= add_to_list('Sandra')
print(l2)

l1:list[str] = add_to_list2('Bob')
add_to_list2('James', l1)
print(l1)

l2 :list[str]= add_to_list2('Sandra')
print(l2)
