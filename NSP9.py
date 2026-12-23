# Implementation of Hash Function using SHA-256 
 
'''import hashlib 
 
message = input("Enter the message: ") 
 
# Convert message to bytes 
message_bytes = message.encode() 
 
# Create hash object 
hash_object = hashlib.sha256(message_bytes) 
 
# Generate hash value 
hash_value = hash_object.hexdigest() 
 
print("Hash Value:", hash_value)'''


import hashlib

message=input("Enter the message:")

message_byte=message.encode()

hash_object=hashlib.sha256(message_byte)

hash_value=hash_object.hexdigest()
print("Hash value",hash_value)