# Digital Signature Implementation using Hashing 
 
'''import hashlib 
 
# Function to create digital signature 
def create_signature(message): 
     
    hash_object = hashlib.sha256(message.encode()) 
    signature = hash_object.hexdigest() 
     
    return signature 
 
 
# Function to verify digital signature 
def verify_signature(message, signature): 
 
    new_hash = hashlib.sha256(message.encode()).hexdigest() 
 
    if new_hash == signature: 
        print("Signature Verified: Message is authentic") 
    else: 
        print("Signature Verification Failed: Message altered") 
 
 
# Main program

message = input("Enter the message: ") 
 
signature = create_signature(message) 
 
print("\nGenerated Digital Signature:") 
print(signature) 
 
print("\nVerifying Signature...") 
verify_signature(message, signature)'''




# Digital Signature Implementation using Hashing 


import hashlib

def create_signature(message):

    hash_object=hashlib.sha256(message.encode())
    signature=hash_object.hexdigest()

    return signature


def verify_signature(message,signature):

    new_hash=hashlib.sha256(message.encode()).hexdigest()

    if new_hash==signature:
        print("Signature Verified : Message is Authentic")
    else:
        print("Signature Verification Failed: Message altered")


message=input("Enter the message:")

signature=create_signature(message)

print("\nGenerated Digital Signature:")
print(signature)

print("\nVerifying Signature...")
verify_signature(message,signature)
