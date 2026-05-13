# Create an empty list
empty_list = []
print()

# A list of numbers
numbers = [1,2,3,4,5]
print(numbers)

list1 = ['physics' , 'chemistry' , 1997 , 2000]
list2 = ["a" , "b" , "c" , "d"]

list = [1,2,3,4,5]
# Accesssing the elements of the list
print(list[3])
# Reversing the list
print(list[::-1])
# copy / duplicate
print(list*2)

print("--Accessing all the list items at once--")
L = [4,5,3,1,1,8]
for i in L:
    print( i , end = " , ")

# Sorting all the elements of the list
L.sort()
print("\nList after sorting: ", L)    

print("Minimum value in the list" , min(L))
print("Maximum value in the list" , max(L))
print("Length of the list" , len(L))    

# Adiing new numbers
L.append(50)
print(L)

#Deleting numbers
print(L.remove(8))
print(L)

# Reversing numbers
print(L.reverse())
print(L)  

sum = 0
for i in L:
    sum = sum + i
print("Sum of the elments of the list" , sum)

list = [12 , 3 , [0.1,0.2,0.3] , ' Name ']