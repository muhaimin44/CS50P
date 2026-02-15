import sys
if len(sys.argv)<2:
    sys.exit("Too few command-line arguments")
if len(sys.argv)>2:
    sys.exit("Too many command-line arguments")
first,second = sys.argv[1].split('.')
if not second == 'py':
    sys.exit("Not a Python file")
file = open(sys.argv[1],"r")
lines_list = file.readlines()
count = 0
for i in lines_list:
    if i.strip() == ''or i.strip()[0]=='#':
        continue
    else:
        count+=1
print(count)
file.close()