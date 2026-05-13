list = ['abc' , 'cfc' , 'xyz' , 'aba' , '1221']
count = 0
res_list = []

for i in list:
    if i[0] == i[-1]:
        count = count + 1   
        res_list.append(i)

print("List of words with first and last characters being the same\n" , res_list)
print("Number of words having the first and last character same: " , count)        