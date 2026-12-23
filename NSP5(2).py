'''import socket

s = socket.socket()
s.bind(('127.0.0.1', 5000))
s.listen(1)

print("Server running on port 5000...")
input("Press ENTER to stop...")'''

import socket 

s=socket.socket()
s.bind(('127.0.0.1',5000))
s.listen(1)

print("Server running on port 5000...")
input("PresS enter to stop...")