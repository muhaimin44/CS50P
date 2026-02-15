import sys
import csv
from tabulate import tabulate
if len(sys.argv)<2:
    sys.exit("Too few command-line arguments")
if len(sys.argv)>2:
    sys.exit("Too many command-line arguments")
first,second = sys.argv[1].split('.')
if not second == 'csv':
    sys.exit("Not a CSV file")

file = open(sys.argv[1],"r")
reader = csv.DictReader(file)

print(tabulate(reader,headers="keys", tablefmt="grid"))