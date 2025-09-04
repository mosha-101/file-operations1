file=open("codingal.txt" , 'r')
print(file.readline())
file.close()

file=open("codingal.txt" , 'r')
print("######################################################################")
for i in range(4):
    print(file.readline())
file.close()