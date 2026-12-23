# Asymmetric Encryption using RSA 
 
import random 
 
def gcd(a, b): 
    while b != 0: 
        a, b = b, a % b 
    return a 
def generate_keys(): 
    p = 3
    q = 11 
    n = p * q 
    phi = (p - 1) * (q - 1) 
 
    e = 3 
    while gcd(e, phi) != 1: 
        e += 1 
    d = 1 
    while (d * e) % phi != 1: 
        d += 1 
 
    return ((e, n), (d, n)) 
 
def encrypt(message, public_key): 
    e, n = public_key 
    return [(ord(char) ** e) % n for char in message] 
 
def decrypt(cipher, private_key): 
    d, n = private_key 
    return ''.join([chr((char ** d) % n) for char in cipher]) 
 
public_key, private_key = generate_keys() 
message = input("Enter message: ") 
encrypted_msg = encrypt(message, public_key) 
print("Encrypted message:", encrypted_msg) 
decrypted_msg = decrypt(encrypted_msg, private_key) 
print("Decrypted message:", decrypted_msg) 