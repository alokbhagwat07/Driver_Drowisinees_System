# Symmetric Encryption using Caesar Cipher

def encrypt(text, shift): 
    result = "" 
     
    for char in text: 
        if char.isalpha(): 
            base = 65 if char.isupper() else 97 
            result += chr((ord(char) - base + shift) % 26 + base) 
        else: 
            result += char 
             
    return result 
 
 
def decrypt(text, shift): 
    result = "" 
     
    for char in text: 
        if char.isalpha(): 
            base = 65 if char.isupper() else 97 
            result += chr((ord(char) - base - shift) % 26 + base) 
        else: 
            result += char 
             
    return result 
 
 
message = input("Enter message: ") 
shift = 3 
 
encrypted = encrypt(message, shift) 
print("Encrypted Message:", encrypted) 
 
decrypted = decrypt(encrypted, shift) 
print("Decrypted Message:", decrypted)