from pyfiglet import Figlet
from random import choice
import sys
figlet = Figlet()
if len(sys.argv) == 1:
    font_name = choice(figlet.getFonts())
elif len(sys.argv) == 3:
    if sys.argv[1] =='-f' or sys.argv[1] == '--font':
        font_name = sys.argv[2]
    else:
        sys.exit("Invalid usage")
else:
    sys.exit("Invalid usage")
figlet.setFont(font=font_name)

s = input("Input: ")
print("Output:", figlet.renderText(s))
