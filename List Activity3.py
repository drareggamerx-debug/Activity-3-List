lst = input("Enter a list of numbers separated by space: ").split()
lst = [int(i) for i in lst]
print("original list: ", lst)
sum = 0
for i in lst:
    sum += i
print("sum of all the items in the list: ", sum)
print("average of all the items in the list: ", sum/len(lst))
lst.sort()
print("largest number in the list: ", lst[-1])
print("smallest number in the list: ", lst[0])