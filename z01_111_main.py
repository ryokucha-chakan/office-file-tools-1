# GUIのイベント処理（ファイル名変更・チップ収集・PDFパスワード）

from z01_112_gui_top import make_window
from z01_113_def import make_new_filename,make_change_filename
from z01_114_pw import pdf_pw
from z01_115_get_chips import make_dic,new_folders,get_chips
import TkEasyGUI as eg
from pathlib import Path
from pprint import pprint

window = make_window()

while window.is_running():
    event, values = window.read()
    print("#", event, values)


    if event == "*.xlsx" or event == "*.xlsm" or event == "*.csv" or event =="*.txt" or event == "*.docx" or event == "*.pdf"  or event == "*.zip" or event ==  "*.jpg":
        folder = values["-folderpath-"]
        folder = Path(folder)

        file_lists= []
        if values["*.xlsx"]:
            for i in folder.glob("*.xlsx"):
                file_lists.append(i.name)


        if values["*.xlsm"]:
            for i in folder.glob("*.xlsm"):
                file_lists.append(i.name)

        if values["*.csv"]:
            for i in folder.glob("*.csv"):
                file_lists.append(i.name)

        if values["*.txt"]:
            for i in folder.glob("*.txt"):
                file_lists.append(i.name)

        if values["*.docx"]:
            for i in folder.glob("*.docx"):
                file_lists.append(i.name)

        if values["*.pdf"]:
            for i in folder.glob("*.pdf"):
                file_lists.append(i.name)

        if values["*.zip"]:
            for i in folder.glob("*.zip"):
                file_lists.append(i.name)

        if values["*.jpg"]:
            for i in folder.glob("*.jpg"):
                file_lists.append(i.name)


        window["-file_list-"].update(values=file_lists)
        window["-file_list-"].select_values(file_lists)


    if event == "-OK-":
        folder = values["-folderpath-"]
        folder = Path(folder)
        select_files = values["-file_list-"]


        if select_files:

            if not values["-change_box-"] :

                top_entry = values["-top_input-"]
                bottom_entry = values["-bottom_input-"]
                top_no = ""
                bottom_no = ""


                make_new_filename(folder,select_files,top_entry,bottom_entry)
                window["-file_list-"].update(values=[])
                window["-folderpath-"].update("")
                ext_keys = ["*.xlsx", "*.xlsm", "*.csv", "*.txt", "*.docx", "*.pdf", "*.zip", "*.jpg"]
                for i in ext_keys:
                    window[i].update(value=False)


            else:
                change_target = values["-change_taget-"]
                change_entry = values["-change_entry-"]
                make_change_filename(folder,select_files,change_target,change_entry)

                window["-file_list-"].update(values=[])
                window["-folderpath-"].update("")
                window["-change_taget-"].update("")
                window["-change_entry-"].update("")
                window["-change_box-"].update(value=False)

                ext_keys = ["*.xlsx", "*.xlsm", "*.csv", "*.txt", "*.docx", "*.pdf", "*.zip", "*.jpg"]
                for i in ext_keys:
                    window[i].update(value=False)


        else:
            eg.popup("選択してください")


    if event == "-pw_folderpath-":
        pdf_folder = values["-pw_folderpath-"]
        pdf_folder = Path(pdf_folder)
        pass_1 = values["-password_1-"]
        pass_2 = values["-password_2-"]

        pdf_lists=[]
        for pdf in pdf_folder.glob("*.pdf"):
            if  not pdf.name.endswith("pw.pdf"):
                pdf_lists.append(pdf.name)

            window["-pdf_file_list-"].update(values=pdf_lists)

    if event == "-pdf_OK-":
        pdf_folder = values["-pw_folderpath-"]
        pdf_folder = Path(pdf_folder)
        select_files = values["-pdf_file_list-"]

        pass_1 = values["-password_1-"]
        pass_2 = values["-password_2-"]

        if select_files:
            if values["-password_1-"] == values["-password_2-"]:
                pdf_pw(pdf_folder,select_files,pass_1,pass_2)
                eg.popup("パスワード設定完了",pass_2)
                window["-pdf_file_list-"].update(values=[])
                window["-password_1-"].update("")
                window["-password_2-"].update("")
                window["-pw_folderpath-"].update("")
            else:
                eg.popup("パスワード相違\n再入力してください")

        else:
            eg.popup("選択してください")


    if event == "-get-":
            if values["-get_filepath-"] and values["-get_folderpath-"]:
                input_file  = values["-get_filepath-"]
                output_folder_path = Path(input_file).parent
                input_folder = values["-get_folderpath-"]
                chip_folder = Path(input_folder)


                xl_dic = make_dic(input_file)
                new_folders(xl_dic,output_folder_path)
                get_chips(xl_dic,input_folder,output_folder_path)
                eg.popup("収集完了")
                window["-get_filepath-"].update("")
                window["-get_folderpath-"].update("")

            else:
                eg.popup("選択してください")


window.close()
