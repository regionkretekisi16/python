from docx import Document
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
import os

def word_to_pdf(word_path, pdf_path):
    doc = Document(word_path)
    c = canvas.Canvas(pdf_path, pagesize=letter)
    width, height = letter
    y = height - 40  # Mulai dari atas

    for para in doc.paragraphs:
        text = para.text.strip()  # Hapus spasi kosong di awal/akhir
        if text:
            c.drawString(50, y, text)
            y -= 20  # Turun ke baris berikutnya

            if y < 40:  # Jika mencapai akhir halaman, buat halaman baru
                c.showPage()
                y = height - 40

    c.save()
    print(f"Converted {word_path} to {pdf_path}")

def pdf_to_word(pdf_path, word_path):
    from pdf2docx import Converter
    cv = Converter(pdf_path)
    cv.convert(word_path, start=0, end=None)
    cv.close()
    print(f"Converted {pdf_path} to {word_path}")

if __name__ == "__main__":
    choice = input("Pilih konversi (1: Word ke PDF, 2: PDF ke Word): ")

    if choice == "1":
        word_file = input("Masukkan path file Word (.docx): ").strip('"')
        pdf_file = os.path.splitext(word_file)[0] + ".pdf"
        word_to_pdf(word_file, pdf_file)

    elif choice == "2":
        pdf_file = input("Masukkan path file PDF: ").strip('"')
        word_file = os.path.splitext(pdf_file)[0] + ".docx"
        pdf_to_word(pdf_file, word_file)

    else:
        print("Pilihan tidak valid!")
