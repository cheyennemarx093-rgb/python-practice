ints_to_come = int(input())
int_list = []

for i in range(ints_to_come):
    next_num = int(input())
    int_list.append(next_num)

int_list.sort(reverse = True)#descending order

print(int_list)