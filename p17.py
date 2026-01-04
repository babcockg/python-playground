from itertools import groupby
from operator import itemgetter

people:list[dict[str,str  | int]] = [
    {'name':'James', 'age':30, 'city':'New York'},
    {'name':'Alice', 'age':25, 'city':'Los Angeles'},
    {'name':'Bob', 'age':35, 'city':'Phoenix'},
    {'name':'Charlie', 'age':40, 'city':'San Francisco'},
    {'name':'David', 'age':35, 'city':'Phoenix'},
    {'name':'Eve', 'age':35, 'city':'Phoenix'},
    {'name':'Frank', 'age':35, 'city':'Dallas'},
    {'name':'Grace', 'age':35, 'city':'Atlanta'},
    {'name':'Henry', 'age':35, 'city':'Phoenix'},
    {'name':'Ian', 'age':29, 'city':'Phoenix'},
    {'name':'Jack', 'age':31, 'city':'Phoenix'},
    {'name':'Katie', 'age':26, 'city':'Portland'},
    {'name':'Liam', 'age':34, 'city':'Atlanta'},
    {'name':'Mia', 'age':24, 'city':'Boston'},
    {'name':'Oliver', 'age':30, 'city':'Seattle'}
]

get_city:itemgetter = itemgetter('city')
sorted_cities:list[dict[str,str|int]] = sorted(people,key=get_city)

grouped_people: groupby = groupby(sorted_cities, key = get_city)
for city,group in grouped_people:
    print(f"{city} {len(list(group))}")

grouped_people: groupby = groupby(sorted_cities, key = get_city)
for city,group in grouped_people:
    print(f"City: {city}")
    for person in group:
        print(f"  - Name: {person['name']}, Age: {person['age']}")
