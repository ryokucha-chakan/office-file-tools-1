# メインウィンドウの作成

import TkEasyGUI as eg

# ウィンドウを作成して返す
def make_window():


    exl_frame = [

        [eg.Checkbox(".xlsx",key="*.xlsx", enable_events=True),eg.Text("  "),eg.Checkbox(".csv",key="*.csv",  enable_events=True),eg.Text("  "),eg.Checkbox(".txt",key="*.txt", enable_events=True)],
        [eg.Checkbox(".xlsm",key="*.xlsm", enable_events=True),eg.Text(""),eg.Checkbox(".docx",key="*.docx", enable_events=True),eg.Text(""),eg.Checkbox(".pdf",key="*.pdf",  enable_events=True)],
        [eg.Checkbox(".zip",key="*.zip", enable_events=True),eg.Text("   "),eg.Checkbox(".jpg",key="*.jpg", enable_events=True),],
        ]


    left_tab_1 =[
        [eg.Text("フォルダ選択:")],
        [eg.Input("", key="-folderpath-",enable_events=True,size=(25,1)), eg.FolderBrowse(title="フォルダ選択",target_key="-folderpath-")],
        [eg.Frame("拡張子選択:", layout=exl_frame, pad=(8, 8))],


        [eg.Text("先   頭："),eg.Input("",key="-top_input-")],
        [eg.Text("末   尾："),eg.Input("",key="-bottom_input-")],

        [eg.HSeparator()],
        [eg.Text("置    換："),eg.Checkbox("入力  /",key="-change_box-",enable_events=True),],
        [eg.Text("置換前："),eg.Input("",key="-change_taget-",enable_events=True)],
        [eg.Text("置換後："),eg.Input("",key="-change_entry-",enable_events=True)],


        ]

    right_tab_1 =[
        [eg.Text("ファイル選択")],
        [eg.Listbox(values=[],key="-file_list-",select_mode="multiple",size=(30,16))],


        [eg.Button("OK",key="-OK-")],


    ]


    tab_1 = [[eg.Column(left_tab_1,vertical_alignment="top",text_align="left"),
            eg.VSeparator(),
            eg.Column(right_tab_1,vertical_alignment="top",text_align="left")]]

    tab_2 = [
            [eg.Text("")],
            [eg.Text("ファイル選択")],
            [eg.Input("", key="-get_filepath-",enable_events=True,size=(31,1)), eg.FileBrowse(title="ファイル選択",target_key="-get_filepath-",file_types=(("Excel", "*.xlsx"),))],
            [eg.Text("収集フォルダ選択")],
            [eg.Input("", key="-get_folderpath-",enable_events=True,size=(31,1)), eg.FolderBrowse(title="収集先フォルダ選択",target_key="-get_folderpath-",)],
            [eg.Button("収集",key="-get-")],
            ]

    tab_3 = [
        [eg.Text("フォルダ選択:")],
        [eg.Input("", key="-pw_folderpath-",enable_events=True,size=(31,1)), eg.FolderBrowse(title="フォルダ選択",target_key="-pw_folderpath-",)],

        [eg.Text("ファイル選択")],
        [eg.Listbox(values=[],key="-pdf_file_list-",default_values=[],select_mode="multiple",size=(31,12))],

        [eg.Text("パスワード："),eg.Input("", key="-password_1-", password_char="*",enable_events=True)],
        [eg.Text("確       認："),eg.Input("", key="-password_2-", password_char="*",enable_events=True)],
        [eg.Button("OK",key="-pdf_OK-")]
        ]


    tab_s = [[eg.Tab("収集",tab_2),
            eg.Tab("変更",tab_1),
            eg.Tab("pw・zip",tab_3)
            ]]

    layout = [[eg.TabGroup(tab_s)]]

    window = eg.Window(
        "自主制作①",
        layout=layout,
        size=(380,430),
        finalize=True,
        resizable=True,
    )
    return window
