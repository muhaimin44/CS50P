from datetime import date
import inflect
import sys
p = inflect.engine()
def difference(year,month,day):
    today =date.today()
    birthday = date(year,month,day)
    age = abs(birthday-today)
    minutes = age.days*24*60
    return p.number_to_words(minutes).replace(" and ",' ').capitalize()+" minutes"


def main():
    today =date.today()
    try:
        year, month, day = input("Date of Birth: ").split('-')
        year = int(year)
        month = int(month)
        day = int(day)
    except ValueError:
        sys.exit("Invalid Date")

    print(difference(year,month,day))



if __name__ == "__main__":
    main()