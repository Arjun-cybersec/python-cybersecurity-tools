import socket

 target = input("enter target ip")
 ports = [20, 52, 54, 86]

print(f"\nScanning{target}...\n")

for ports in ports:
  s = socket.socket(.AF_INET, socket.SOCK_STREAM)
  s.settimeout(1)

results = s.connect_ex((target_ip))
if results == 0:
  print(f"Port{port}is OPEN")
else:
    print(f"Port{port}is closed")
  s.close()
