size = 0
def reverse(index,num):
    global size
    if index == len(num):
        return
    temp = num[index]
    index += 1
    reverse(index, num)
    # finalList.append(temp)
    num[size] = temp
    size += 1

num = [10,20,30,40,50]
reverse(0, num)
print(num)


