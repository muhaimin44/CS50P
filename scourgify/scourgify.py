import sys
import csv
if len(sys.argv)<3:
    sys.exit("Too few command-line arguments")
if len(sys.argv)>3:
    sys.exit("Too many command-line arguments")
first,second = sys.argv[1].split('.')
if not second == 'csv':
    sys.exit("Not a CSV file")

file1 = open(sys.argv[1],"r")
file2 = open(sys.argv[2],"w")
reader = csv.DictReader(file1)
writer = csv.DictWriter(file2,fieldnames=["first","last","house"])
writer.writeheader()

for row in reader:
    last,first = row["name"].split(',')
    first = first.strip()
    writer.writerow({"first":first,"last":last,"house":row["house"]})
