numbers = [12,11,12,124,123]
print(numbers[0])

numbers.append(125)
print(numbers)

numbers[2] = 122
print(numbers)
numbers.insert(2, 121)
print(numbers)

print(len(numbers))
print(numbers[len(numbers)-1])

print(numbers[-1])

numbers.remove(11)
print(numbers)

print(numbers.index(122))

# numbers.clear()

removed = numbers.pop()
print(removed)
print(numbers)
numbers.sort()
print(numbers)

sample = [24,12,32,1,27,3]
sample.sort()
print(sample)