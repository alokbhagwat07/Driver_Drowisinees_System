# Encryption and Decryption using Caesar Cipher 
 
'''def encrypt(text, shift): 
    result = "" 
 
    for char in text: 
        if char.isalpha(): 
            ascii_offset = 65 if char.isupper() else 97 
            result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset) 
        else: 
            result += char 
 
    return result 
 
 
def decrypt(text, shift): 
    result = "" 
 
    for char in text: 
        if char.isalpha(): 
            ascii_offset = 65 if char.isupper() else 97 
            result += chr((ord(char) - ascii_offset - shift) % 26 + ascii_offset) 
        else: 
            result += char 
 
    return result 
 
 
text = input("Enter the message: ") 
shift = int(input("Enter shift value: ")) 
 
encrypted_text = encrypt(text, shift) 
print("Encrypted Text:", encrypted_text) 
 
decrypted_text = decrypt(encrypted_text, shift) 
print("Decrypted Text:", decrypted_text)'''





# encryption and decryption using caesar cipher 

def encrypt(text ,shift):
    result=""

    for char in text:
        if char.isalpha():
            ascii_offset=65 if char.isupper() else 97
            result+=chr((ord(char)-ascii_offset +shift) %26 + ascii_offset)
        else:
            result+=char

    return result

def decrypt(text,shift):
    result="" 

    for char in text:
        if char.isalpha():
            ascii_offset=65 if char.isupper() else 97 
            result+=chr((ord(char)-ascii_offset-shift) % 26 + ascii_offset)
        else:
            result+=char

    return result


text=input("Enter Message:")
shift=int(input("Enter The value:"))

encrypt_text=encrypt(text,shift)
print("Encrypted text:",encrypt_text)

decrypted_text=decrypt(encrypt_text,shift)
print("decrpted text:",decrypted_text)