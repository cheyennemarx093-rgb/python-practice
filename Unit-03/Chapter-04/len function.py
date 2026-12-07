user_string = input()
string_length = len(user_string)

for index in range(string_length, -1, -1, -1):
    print(f'{index}:{user_string[index]}')
     