1.
dict1={'brand':'Toyota','year':2020,'color':'red'}
print(dict1)
2.
dict2={'brand':'Toyota','year':2020,'color':'red'}
x=dict2['brand']
print(x)
3.
dict3={'brand':'Toyota','year':2020,'color':'red'}
x=dict3.get("house", 100000)
print(x)
4.
dict4={'brand':'Toyota','year':2020,'color':'red'}
x = dict4.get("price", 15000)
print(x)
5.
dict5={'brand':'Toyota','year':2020,'color':'red'}
del dict5['year']
print(dict5)
6.
dict6={'brand':'Toyota','year':2020,'color':'red'}
print(dict6.pop('color'))
print(dict6)
7.
dict7={'brand':'Toyota','year':2020,'color':'red'}
print(dict7.popitem())
8.
dict8={'brand':'Toyota','year':2020,'color':'red'}
for i in dict8.keys():
    print(i)
9.
dict9={'brand':'Toyota','year':2020,'color':'red'}
for i in dict9.values():
    print(i)
10.
dict10={'brand':'Toyota','year':2020,'color':'red'}
for i in dict10.items():
    print(i)
11.
cars={1:{"brand":"BMW","year":2021},2:{"brand":"Audi","year":2022}}
print(cars.get(1))
12.
dict11={'brand':'Toyota','year':2020,'color':'red'}
dict11.update({"price":1000000})
print(dict11)
print(x)
13.
dict12={'brand':'Toyota','year':2020,'color':'red'}
print(dict1.copy())
14.
dict13={'brand':'Toyota','year':2020,'color':'red'}
for x in dict13:
  print(x)
15.
dict14={'brand':'Toyota','year':2020,'color':'red'}
dict14.clear()
print(dict14)
16.
17.
18.
dict14={'brand':'Toyota','year':2020,'color':'red'}
print(dict14.fromkeys("ism","Javohir"))
19.
res = 0
dict1={
    'matematika':5,
    'ingliz_tili':4,
}

for val in dict1.values():
    res = res + val
orta = res / len(dict1)
print(orta)
20.
car2= {
  "brand": "Horse",
  "model": "lamborghini",
  "year": 1964
}
x = car2.values()
print(x)