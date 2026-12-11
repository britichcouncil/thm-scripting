import base64

file = open('flag.txt','r')
flag = file.readline().strip().encode()
file.close()


for x in range (0,50):
	flag = base64.b64decode(flag)

print(f"Here is the flag: {flag}")