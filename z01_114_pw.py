# PDFにパスワードを設定する処理（要: pypdf）

from pypdf import PdfReader, PdfWriter
from pathlib import Path

# 選択したPDFにパスワードを設定し、_pw付きで保存する
def pdf_pw(pdf_folder,select_files,pass_1,pass_2):
    for pdf in select_files:
        input_pdf = Path(pdf_folder).joinpath(pdf)

        input_pdf_name = input_pdf.stem
        output_pdf = f"{input_pdf_name}_pw.pdf"
        output_pdf = Path(pdf_folder).joinpath(f"{input_pdf_name}_pw.pdf")

        password_1 = pass_1
        password_2 = pass_2
        print("password_1",password_1,"password_2",password_2)


        reader = PdfReader(input_pdf)
        writer = PdfWriter()

        writer.append_pages_from_reader(reader)
        writer.encrypt(password_2)

        with open(output_pdf,"wb") as f:
            writer.write(f)


            print("パスワード設定が完了しました")
