amount_to_shift1 = int(input())
amount_to_shift2 = int(input())
amount_to_shift3 = int(input())
encrypted_message = ""
for character in unencrypted_message:
    if character.isaplha():
        unencrypted_ascii = ord(character)
        
        if key_counter % 3 == 0:
            encrypted_ascii = unencrypted_ascii + amount_to_shift1
        elif key_counter % 3 == 1:
            encrypted_acii = unehncrypted_ascii + amount_to_shift2
        elif key_counter % 3 == 2:
            encrypted_acii = unehncrypted_ascii + amount_to_shift3
        key_counter += 1
        
        if 65 <= unencrypted_ascii <= 90:
            if encrypted_ascii < 65:
                encrypted_ascii += 26
            elif encrypted_ascii > 90:
                encrypted_ascii -= 26
        elif 97 <= unencrypted_ascii <= 122:
            if encrypted_ascii < 97:
                encrypted_ascii += 26
        elif encrypted_ascii > 122:
                encrypted_ascii -= 26
        encrypted_char = chr(encrypted_ascii)
            
        encrypted_message += encrypted_char
else:
    encrypted_message += character #character is a space
print(encrypted_message)
            
            
 

  