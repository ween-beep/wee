#start with an empty list
my_list = []

#add some nurmbers to the list

my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)


#insert 15 into the second position
my_list.insert(1, 15)


#add more nurmbers to the end of the list

my_list.extend([50, 60, 70,])

#remove the last nurmber from the list
my_list.pop()

#sort thr list in order ftom the smallest to largest
my_list.sort()

#find the postionof thenurmber 30
index_of_30 = my_list.index(30)
print("Index of 30:", my_list)

#show the final list
print( "Final list:", my_list)

