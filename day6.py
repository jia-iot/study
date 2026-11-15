try:
    age=int(input("请输入年龄："))
    print(f"你的年龄是：{age}")
except:
    print("年龄输入错误")
print("程序结束")

from pathlib import Path
file_path=Path("student.txt")
if file_path.exists():
    try:
      with open("student.txt","r",encoding="utf-8") as file:
        content= file.read()
        print(content)
    except FileNotFoundError:
        print("读取失败,文件不存在")
else:
    print("文件不存在")

