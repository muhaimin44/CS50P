from PyPDF2 import PdfWriter, PdfReader
import sys
import fitz


def get_mode():
    print("Mode of operation?\n\tA. Merge\n\tB. Extract\n\tC. Invert")
    str = input("\t--> ").strip().lower()
    if str == 'm' or str[0]=='a':
        return "merge"
    elif str == 'e' or str[0]=='b':
        return "extract"
    elif str == 'i' or str[0]=='c':
        return "invert"

    elif str in "merge":
        return "merge"
    elif str in "extract":
        return "extract"
    elif str in "invert":
        return "invert"

    else:
        print("Invalid Mode.")

def merge(file_1,file_2,out_pdf_name):
    merger = PdfWriter()

    try:
        input1 = open(file_1, "rb")
    except FileNotFoundError:
        sys.exit(f"\"{file_1}\" not found.")
    try:
        input2 = open(file_2, "rb")
    except FileNotFoundError:
        sys.exit(f"\"{file_2}\" not found.")

    merger.append(input1)
    merger.append(input2)

    #out_pdf_name = input("Name of the merged pdf : ").strip()
    output = open(f"{out_pdf_name}.pdf", "wb")
    merger.write(output)

    merger.close()
    output.close()
    print(f"The pdf is saved as \"{out_pdf_name}.pdf\"")
    return True


def extract(file_1,page_range,out_pdf_name):
    reader = PdfReader(file_1)
    extractor = PdfWriter()

    try:
        input1 = open(file_1, "rb")
    except FileNotFoundError:
        sys.exit(f"\"{file_1}\" not found.")

    try:
        starting, ending = page_range.split('-')
    except ValueError:
        sys.exit("Invalid Range.")
    starting = int(starting)-1
    ending = int(ending)

    if ending > len(reader.pages) or starting < 0:
        sys.exit("Range out of bounds.")

    extractor.append(fileobj=input1, pages=(starting, ending))

    #out_pdf_name = input("Name of the extracted pdf : ").strip()

    output = open(f"{out_pdf_name}.pdf", "wb")
    extractor.write(output)

    extractor.close()
    output.close()
    print(f"The pdf is saved as \"{out_pdf_name}.pdf\"")

    return True

def invert(file_1,out_pdf_name):
    try:
        doc = fitz.open(file_1)
    except FileNotFoundError:
        sys.exit(f"\"{file_1}\" not found.")

    for page in doc:
        pix = page.get_pixmap()
        pix.invert_irect(pix.irect)
        page.insert_image(page.rect, pixmap=pix)

    #out_pdf_name = input("Name of the inverted pdf : ").strip()

    doc.save(f"{out_pdf_name}.pdf")
    doc.close()
    print(f"The pdf is saved as \"{out_pdf_name}.pdf\"")

    return True

def main():
    mode = get_mode()

    if mode == 'merge':
        print("Please Enter the file names -")
        file_1 = input("\tFile 1 :").strip()
        file_2 = input("\tFile 2 :").strip()
        merge(file_1,file_2,"merged")
    
    elif mode == 'extract':
        file_1 = input("Enter the name of the pdf :").strip()
        page_range = input("Please enter the range of pages you want to extract : ").strip()
        extract(file_1,page_range,"extracted")

    elif mode == 'invert':
        file_1 = input("Enter the name of the pdf :").strip()
        invert(file_1,"inverted")


if __name__ == '__main__':
    try:
        main()
    except EOFError:
        sys.exit("\nProgram cancelled.")