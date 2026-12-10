ints_to_come = int(input())
int_list = []

for i in range(ints_to_come):
    next_num = int(input())
    int_list.append(next_num)
    
sorted_list =sorted(unsorted_list)
int_list.sort(reverse = True)#descending order

print(int_list)

print(f'unsorted list: {int_list}')
print(f'sorted list: {sorted_list}')