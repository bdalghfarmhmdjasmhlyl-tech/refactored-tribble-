list = [1 , 2 , 3]



print(list)   #[1, 2, 3]




print(list[2])  #3

#____________________________________________________



list[2] = (90)  
print(list)     #[1, 2, 90]




list.append(4)

print(list)   #[1, 2, 90, 4]



list.remove(2)

print(list)   #[1, 90, 4]




list = [1, 2, 3, 4, 5, 6, 7, "aun"]

list.remove("aun")

print(list) #[1, 2, 3, 4, 5, 6, 7,]




list.pop(323)

print(list)  #[323, 4]




print(len(list)) #2