from Crypto.Cipher import DES
from Crypto.Util.Padding import pad , unpad 

key=b'8bytekey'

cipher=DES.new(key,DES.MODE_ECB)

message=input("Enter Message:")

encrypted_text=cipher.encrypt(pad(message.encode(),8))

print("Encrypted Message:",encrypted_text)

decrypted_text=unpad(cipher.decrypt(encrypted_text),8)

print("Decrypted message:",decrypted_text.decode())