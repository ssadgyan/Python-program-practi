list1 =[1, 2, 1]
list2 =[1, 2, 3]

copy_list1 = list1.copy()
copy_list2 = list2.copy()

copy_list1.reverse()
copy_list2.reverse()

if copy_list1 == list1:
    print("list1 is a palindrome" , copy_list1 , list1)

if copy_list2 == list2:
    print("list2 is a palindrome" , copy_list2 , list2)
else:
    print("list2 is not a palindrome" , copy_list2 , list2)