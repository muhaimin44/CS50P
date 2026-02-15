# PDF Processor
## Video Demo: [Watch here](https://youtu.be/eaz71ZrZpFg)
### Description :
This project, titled **PDF Processor**, is a command-line utility built in Python that simplifies common PDF management tasks. I chose this project because many existing PDF tools are either locked behind expensive subscriptions or require uploading sensitive documents to online web servers. This tool provides a local, secure, and free alternative.

The application is structured around a main execution loop and several specialized functions:

1. **User Interaction & Input Parsing :** The `get_mode` function acts as the gatekeeper, utilizing flexible string matching to allow users to select their operation via letters (A, B, C) or full keywords (merge, extract, invert) or (m,e,i). This makes the tool more user-friendly and resilient to minor typos.

2. **File Merging Logic :** The `merge` function utilizes the `PyPDF2.PdfWriter` class. It opens two source files in read-binary mode, appends them to a writer object and then commits the merged content to a new physical file. It includes error handling to ensure that if a file name is misspelled, the program exits gracefully rather than crashing.

3. **Precision Extraction :** The `extract` function is designed for targeted document management. It takes a user defined string range, parses it into integers, and adjusts for Python's zero-based indexing. I implemented a boundary check to ensure the requested range does not exceed the total page count of the document, preventing index errors.

4. **Visual Manipulation (Inversion) :** The `invert` function is the most technically complex part of the project. It uses `PyMuPDF` (fitz) to access the underlying pixmap of each page. By inverting the color space of the page's image rectangle, it effectively creates a 'Dark Mode' version of any PDF. This is particularly useful for students or researchers who spend long hours reading bright white documents on screens.

By combining `PyPDF2` for structural changes and `PyMuPDF` for graphical changes, this tool demonstrates a comprehensive approach to handling complex file formats in Python.
### Features :
This tool provides a simple, interactive way to manage PDF documents without needing any heavy software.
1. **Merge Mode :** Combines two separate PDF documents into a single file. This is useful for concatenating reports or combining scanned documents.
2. **Extract Mode :** Allows the user to specify a page range (e.g., 1-5) to pull specific pages out of a larger document into a new file.
3. **Invert Mode :** A unique feature that uses the PyMuPDF (fitz) library to invert the colors of every page. This is particularly helpful for "Dark Mode" reading of academic papers or reducing eye strain on bright documents.
### Installation :
To run this project, you will need to install the following dependencies:
```
pip install PyPDF2 PyMuPDF
```
### Usage :
Run the program from your terminal:
```
python project.py
```
1. **Select Mode :** Choose from Merge, Extract, or Invert.
2. **Follow Prompts :** Enter the filenames (ensure they are in the same directory or provide the full path).
3. **Result :** Your new PDF will be generated in the root folder with a descriptive name (e.g., merged.pdf or inverted.pdf).
## This was CS50P!