import os
from tkinter import messagebox
from fpdf import FPDF


# FUNCTIONS
def convert_to_txt(file, file_name):
	with open(file, "r", encoding="utf-8") as f:
		content = f.readlines()

	name = file_name[:-4]
		
	with open(f"2.Text Files Converted/{name}.txt", "a") as f:
		for line in content:
			f.write(line)

def create_pdf(file, file_name):
	# Create a new FPDF object
	pdf = FPDF()

	# Open the text file and read its contents
	with open(file, 'r') as f:
		text = f.read()

	# Add a new page to the PDF
	pdf.add_page()

	# Set the font and font size
	pdf.set_font('Courier', size=6)

	# Write the text to the PDF
	pdf.write(5, text)

	# Save the PDF
	name = file_name[:-4]
	pdf.output(f'3.PDF Files/{name}.pdf')

	# Remove .txt file from text files converted
	os.remove(f'2.Text Files Converted/{file_name}')
	print(f'Delete {file_name}')
	
# PROGRAM
# Create folders
files_to_convert = os.path.exists('1.Files To Convert')
text_files_convert = os.path.exists('2.Text Files Converted')
pdf_folder = os.path.exists('3.PDF Files')

if files_to_convert == False:
	os.mkdir('1.Files To Convert')
	print('Made folder Files To Convert')
if text_files_convert == False:
	os.mkdir('2.Text Files Converted')
	print('Made folder Text Files Converted')
if pdf_folder == False:
	os.mkdir('3.PDF Files')
	print('Made folder PDF Files')

try:
	# Convert .rpt to .txt
	files = os.listdir('1.Files To Convert')

	for file in files:
		convert = f'1.Files To Convert/{file}'
		convert_to_txt(convert, file)
		print(f'Converted {file} to txt')


	# Convert .txt to .pdf
	to_pdf = os.listdir('2.Text Files Converted')

	for file in to_pdf:
		convert = f'2.Text Files Converted/{file}'
		create_pdf(convert, file)
		print(f'Converted {file} to PDF')

	messagebox.showinfo(title="Processing Done", message='Program finished processing files to pdf')
except Exception as error:
	messagebox.showerror(title="Error", message=error)