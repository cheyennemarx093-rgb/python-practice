unencrypted_message = input()
amount_to_shift = int(input())
encrypted_message = ""

for character in unencrypted_message:
    if character != ' ':
        unencrypted_ascii = ord(charatcer)#returns 65 for A
        
        encrypted_ascii = unencrypted_ascii + amount_to_shift
        if unencrypted_ascii < 65:
            encrypted_ascii += 26
        elif encrypted_ascii > 90:
            encrypted_ascii -= 26
            #print(f"encrypted ascii value after the wrap around: {encrypted_ascii}")
        encrypted_char = chr(encrypted_ascii)
    
        encrypted_message += encrypted_char
    else:
        encrpted_message += character
    
print(encrypted_message)
