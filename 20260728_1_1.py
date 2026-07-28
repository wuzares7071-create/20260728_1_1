import os
import shutil

# 您可以直接使用 Python 的 shutil 與 os 模組來達成。shutil.copy2()
# 可以在複製檔案的同時保留原本檔案的修改時間等元資料，
# 而字串處理則能輕鬆將 dog 替換為 cat

def batch_copy_and_rename(
    src_dir, target_dir=None, old_prefix="dog", new_prefix="cat"
):
    """將指定資料夾內的檔案從舊字首 (例: dog001.jpg) 複製並重新命名為新字首 (例: cat001.jpg)

    :param src_dir: 來源資料夾路徑 (例如: './cat_imgs')
    :param target_dir: 複製後存放的目標資料夾 (若為 None 則預設存放在原資料夾)
    :param old_prefix: 欲替換的原本檔名字首 (例如: 'dog')
    :param new_prefix: 替換後的新檔名字首 (例如: 'cat')
    """
    if not os.path.exists(src_dir):
        print(f"錯誤：找不到來源資料夾 '{src_dir}'")
        return

    # 若未指定目標資料夾，預設複製在同一個資料夾
    if target_dir is None:
        target_dir = src_dir
    else:
        os.makedirs(target_dir, exist_ok=True)

    # 取得資料夾內所有檔案
    files = sorted(os.listdir(src_dir))
    copied_count = 0

    for filename in files:
        # 檢查檔名是否以指定的 old_prefix (如 'dog') 開頭
        if filename.startswith(old_prefix):
            # 組合新檔名：將檔頭的 old_prefix 替換為 new_prefix
            new_filename = new_prefix + filename[len(old_prefix) :]

            src_file_path = os.path.join(src_dir, filename)
            target_file_path = os.path.join(target_dir, new_filename)

            # 執行複製檔案 (建立新檔，原本的 dogXXX.jpg 依然會保留)
            shutil.copy2(src_file_path, target_file_path)
            copied_count += 1
            print(f"成功複製: {filename} ➔ {new_filename}")

    print(
        f"\n處理完成！共成功複製並命名了 {copied_count} 個檔案至 '{target_dir}'。"
    )


if __name__ == "__main__":
    # 設定你的資料夾路徑
    folder_path = "./cat_imgs"

    # 執行批次複製與重新命名
    batch_copy_and_rename(
        src_dir=folder_path,
        target_dir=folder_path,  # 若想另外存到別的資料夾，可改為如 './new_folder'
        old_prefix="dog",
        new_prefix="cat",
    )