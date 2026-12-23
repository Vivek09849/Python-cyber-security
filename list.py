number = [1,2,3,4,5,6,7,8,0,8,9]

number.append(10)
print(number)
number.remove(8)
print(number)
number.insert(2, 99)
print(number)
number.sort()
print(number)
number.reverse()
print(number)
number.insert(5, 8)
print(number)
number.pop()
print(number)     
number.extend([11, 12, 13])
print(number)
number.count(8)
print(number)
number.index(12)
print(number)
number.copy()
print(number)
number[0] = 100
print(number)
number[1:3] = [200, 300]
print(number)
number[2:4] = []
print(number)
number += [400, 500]
print(number)
number *= 2
print(number)
number = list(set(number))
print(number)
number = [x for x in number if x % 2 == 0]
print(number)