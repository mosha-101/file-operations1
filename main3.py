file=open('codingal.txt' , 'r')
count=file.readlines()
type(count)
for i in range(1,len(count)+1):
    if (i%2!=0):
        print(count[i-1])
    else:
        pass
file.close()