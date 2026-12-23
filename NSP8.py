
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad,unpad

key=b'1234567890abcdef'

cipher=AES.new(key,AES.MODE_ECB)

message=input("Enter Message:")

encrypted=cipher.encrypt(pad(message.encode(),16))
print("Encrypted message:",encrypted)

decrypted=unpad(cipher.decrypt(encrypted),16)
print("Decrypted Message:",decrypted.decode())