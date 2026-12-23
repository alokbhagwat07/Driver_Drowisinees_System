# Experiment: Encryption and Decryption using Caesar Cipher and Substitution Cipher
'''# -------- Caesar Cipher -------- 
def caesar_encrypt(text, shift): 
    result = ""  
    for char in text: 
        if char.isalpha(): 
            shift_base = 65 if char.isupper() else 97 
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base) 
        else: 
            result += char 
    return result 
def caesar_decrypt(text, shift): 
    result = "" 
    for char in text: 
        if char.isalpha(): 
            shift_base = 65 if char.isupper() else 97 
            result += chr((ord(char) - shift_base - shift) % 26 + shift_base) 
        else: 
            result += char 
    return result 

# -------- Substitution Cipher -------- 
alphabet = "abcdefghijklmnopqrstuvwxyz" 
key = "qwertyuiopasdfghjklzxcvbnm" 
def substitution_encrypt(text): 
    result = "" 
    for char in text: 
        if char in alphabet: 
            index = alphabet.index(char) 
            result += key[index] 
        else: 
            result += char 
    return result 
def substitution_decrypt(text): 
    result = "" 
    for char in text: 
        if char in key: 
            index = key.index(char) 
            result += alphabet[index] 
        else: 
            result += char 
    return result 
# -------- Main Program -------- 
message = input("Enter message: ") 
shift = 3 
print("\n--- Caesar Cipher ---") 
encrypted = caesar_encrypt(message, shift) 
print("Encrypted:", encrypted) 
decrypted = caesar_decrypt(encrypted, shift) 
print("Decrypted:", decrypted) 
print("\n--- Substitution Cipher ---") 
sub_encrypted = substitution_encrypt(message.lower()) 
print("Encrypted:", sub_encrypted) 
sub_decrypted = substitution_decrypt(sub_encrypted) 
print("Decrypted:", sub_decrypted) '''


# substitution cipher 


alphabet="abcdefghijklmnopqrstuvwxyz"
key="qwertyuiopasdfghjklzxcvbnm"

def substitution_encrypt(text):
    result=""

    for char in text:
        if char in alphabet:
            index=alphabet.index(char)
            result+=key[index]
        else:
            result+=char
    
    return result


def substitution_decrypt(text):
    result=""

    for char in text:
        if char in alphabet:
            index=key.index(char)
            result+=alphabet[index]
        else:
            result+=char
    
    return result

message=input("Enter Message:")

print("Substitution Cipher")
encrypt_sub=substitution_encrypt(message)
print("Encrypted:",encrypt_sub)

decryt_sub=substitution_decrypt(encrypt_sub)
print("Decrypted:",decryt_sub)
