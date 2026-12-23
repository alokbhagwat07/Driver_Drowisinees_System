# Implementation of DES Encryption and Decryption 
''' 
from Crypto.Cipher import DES 
from Crypto.Util.Padding import pad, unpad 
 
# DES key must be 8 bytes 
key = b'8bytekey' 
 
cipher = DES.new(key, DES.MODE_ECB) 
 
message = input("Enter message: ") 
 
# Encryption 
encrypted_text = cipher.encrypt(pad(message.encode(), 8)) 
 
print("Encrypted Message:", encrypted_text) 
 
# Decryption 
decrypted_text = unpad(cipher.decrypt(encrypted_text), 8) 
 
print("Decrypted Message:", decrypted_text.decode()) '''


from Crypto.Cipher import DES
from Crypto.Util.Padding import pad , unpad

key=b'8bytekey'

cipher=DES.new(key,DES.MODE_ECB)

message=input("Enter message:")

encrypted_text=cipher.encrypt(pad(message.encode(),8))

print("Encrypted Message:",encrypted_text)

decrypted_text=unpad(cipher.decrypt(encrypted_text),8)
print("Decrypted message:",decrypted_text.decode())
