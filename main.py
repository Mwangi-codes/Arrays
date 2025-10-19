import array as arr

array_num = arr.array("i", [1, 3 , 5, 3, 7, 9, 3])
print("Original array:", str(array_num))

print("The number of occurences of the number three in the array is:", str(array_num.count(3)))

array_num.reverse()
print("The reverse of the array is:")
print(str(array_num))