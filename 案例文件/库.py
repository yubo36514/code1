import os

# 遍历指定目录下的所有txt文件
def find_txt_files(dir_path: str) -> list[str]:
    txt_files = []
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            if file.endswith(".txt"):
                # 获取文件的绝对路径
                abs_path = os.path.abspath(os.path.join(root, file))
                txt_files.append(abs_path)
    return txt_files

# 示例：查找当前目录下的所有txt文件
txt_list = find_txt_files(".")
print("找到的txt文件：")
for file in txt_list:
    print(f"  {file}")
print('='*50)
print("当前工作目录：")
print(os.getcwd())
print('='*50)
print("遍历当前工作目录：")
# 遍历当前工作目录
for root, dirs, files in os.walk(os.getcwd()):
    print("当前路径：", root)
    print("子目录：", dirs)
    print("文件：", files)
    print()  # 空行分隔不同目录的结果