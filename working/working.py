import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    match = re.search(r"^((?:1[0-2])|(?:[0-9])):?([0-5][0-9])?( [AP]M) to ((?:1[0-2])|(?:[0-9])):?([0-5][0-9])?( [AP]M)$",s)
    if match:
        l_h = int(match.group(1))
        try:
            l_m = int(match.group(2))
        except TypeError:
            l_m = 0
        l_ap = match.group(3)
        if l_ap == " AM":
            if l_h == 12:
                l_h = 0
            if l_m == None:
                left = f"{l_h:02d}:00"
            else:
                left = f"{l_h:02d}:{l_m:02d}"
        else:
            if l_h == 12:
                l_h = 12
            else:
                l_h += 12
            if l_m == None:
                left = f"{l_h:02d}:00"
            else:
                left = f"{l_h:02d}:{l_m:02d}"
        r_h = int(match.group(4))
        try:
            r_m = int(match.group(5))
        except TypeError:
            r_m = 0
        r_ap = match.group(6)
        if r_ap == " AM":
            if r_h == 12:
                r_h = 0
            if r_m == None:
                right = f"{r_h:02d}:00"
            else:
                right = f"{r_h:02d}:{r_m:02d}"
        else:
            if r_h == 12:
                r_h = 12
            else:
                r_h += 12
            if r_m == None:
                right = f"{r_h:02d}:00"
            else:
                right = f"{r_h:02d}:{r_m:02d}"
        return f"{left} to {right}"
    else:
        raise ValueError

if __name__ == "__main__":
    main()