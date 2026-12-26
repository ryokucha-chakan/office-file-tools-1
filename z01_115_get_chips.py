# 品番リスト（Excel）をもとにチップ画像を集める処理

from openpyxl import load_workbook,Workbook
import datetime
from pathlib import Path
from openpyxl import Workbook
from pprint import pprint


# Excelの列ごとに、フォルダ名と品番リストの辞書を作る
def make_dic(input_file):
    today = datetime.date.today()


    wb = load_workbook(input_file)
    ws = wb.active

    xl_dic = {}
    for col in ws.iter_cols(min_col=1,values_only=True):
        title = col[0]
        input_list=col[1:]

        if title is None:
            title = f"収集フォルダ_{today}"
        else:
            title = f"{title}_{today}"

        xl_dic[title]=input_list
    return xl_dic

from pathlib import Path

# 辞書のキー名で収集用フォルダを作る
def new_folders(xl_dic,output_folder_path):
    for dic_key_file in xl_dic.keys():

        path = output_folder_path/dic_key_file

        folders = path.mkdir()


import shutil,os

# 品番に合う画像を探して収集フォルダへコピーし、未収集分をExcelに残す
def get_chips(xl_dic,input_folder,output_folder_path):
    xl_chips_list = []
    for dic_key_chips in xl_dic.values():
        for chip in dic_key_chips:
            xl_chips_list.append(f"{chip}.jpg")

    all_chips_lists = Path(input_folder).rglob("*.jpg")

    x_list = []
    for folder,xl_chips in xl_dic.items():
        for xl_chip in xl_chips:
            for img in Path(input_folder).rglob("*.jpg"):
                if img.name == f"{xl_chip}.jpg":
                    img.copy(output_folder_path/folder/img.name)
                    break

            else:
                x_list.append(xl_chip)

        if x_list:
            today = datetime.date.today()
            wb = Workbook()
            ws = wb.active

            for i in x_list:
                ws.append([i])
            wb.save(f"未収集品番一覧{today}.xlsx")
