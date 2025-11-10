#''.join([chr((ord(flag[i]) << 8) + ord(flag[i + 1])) 
#for i in range(0, len(flag), 2)])

#picoCTF 2021

s = "灩捯䍔䙻ㄶ形楴獟楮獴㌴摟潦弸彤㔲挶戹㍽"

for i in s:
    print(chr(ord(i) >> 8))
    print(chr(ord(i) & 255))
