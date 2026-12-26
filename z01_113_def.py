# フォルダ選択・ファイル名の作成と変更など

import os
import TkEasyGUI as eg
from pathlib import Path
import pprint

# 破棄
# ダイアログでフォルダを選択する
def get_in_fld():
    input_folder = eg.popup_get_folder("フォルダを選択してください")
    if not input_folder:
        eg.popup("フォルダが選択されていません")
        return
    return input_folder

# 破棄
# 選択フォルダ内のExcelファイルを列挙する
def get_filename():
    folder = Path(get_in_fld())

    file_path =[]
    for i in folder.glob("*.xlsx"):
        file_path.append(i)

    return folder,file_path

# 破棄
# 先頭・末尾に文字列を付けてファイル名を変更する
def make_new_filename(folder,select_files,top_entry,bottom_entry):

    top_no = ""
    bottom_no = ""


    for filenames in select_files:
        original_file_path = os.path.join(folder,filenames)
        final_file_path = os.path.join(folder,f"{top_no}{top_entry}{Path(filenames).stem}{bottom_entry}{bottom_no}{Path(filenames).suffix}")

        original_path = Path(original_file_path)
        final_path = Path(final_file_path)

        original_path.rename(final_path)

    if final_path.exists():
        eg.popup("完了")

    return original_file_path, final_file_path


from pathlib import Path
import TkEasyGUI as eg


# ファイル名の文字列を置換する
def make_change_filename(folder,select_files,change_target,change_entry):


    for filenames in select_files:
        original_file_path = folder.joinpath(filenames)
        file_name = Path(filenames).stem
        suffix = Path(filenames).suffix

        new_filename = file_name.replace(change_target,change_entry)+suffix
        change_file_path = folder.joinpath(new_filename)
        print(f"変更後パス：{change_file_path}")

        original_file_path.rename(change_file_path)


    if change_file_path.exists():
        eg.popup("完了")

    return original_file_path, change_file_path
