#''.join([chr((ord(flag[i]) << 8) + ord(flag[i + 1])) 
#for i in range(0, len(flag), 2)])

#n = "1234567890"
#s = ''.join([str(int(n[i]) + int(n[i+1])) for i in range(0, len(str(n)), 2)])

#print(s)

s = "灩捯䍔䙻ㄶ形楴獟楮獴㌴摟潦弸彤㔲挶戹㍽"

for i in s:
    print(chr(ord(i) >> 8))
    print(chr(ord(i) & 255))
