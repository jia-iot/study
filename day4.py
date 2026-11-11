def greet():
    print("欢迎来到python学习课堂！")
greet()
greet()
def introduce(name):
    print("我的名字是"+name)
introduce("Tom")
introduce("Jack")
def introduce(name,age):
    print("我的名字是"+name+",今年"+str(age)+"岁。")
introduce("Tom",18)
introduce("Jack",20)
def calculate(a,b):
    print(f"{a+b}")
    print(f"{a*b}")
calculate(10,5)
def calculate(a,b):
    print(f"{a+b}")
    print(f"{a-b}")
    print(f"{a*b}")
calculate(20,8)
def student_info(name,age,score):
    print(f"姓名{name}")
    print(f"年龄{age}岁")
    print(f"成绩{score}分")
student_info("Tom",18,90)
student_info("Jack",20,85)
def welcome(name, age):
    print(f"姓名{name}")
    print(f"年龄{age}")
    print("欢迎学习python！")
welcome("Tom",18)
welcome("Jack",20)
welcome("Alice",19)
def product_info(name,price):
    print(f"商品名称{name}")
    print(f"商品价格{price}")
product_info("苹果",5)
product_info("香蕉",3)
product_info("西瓜",10)
def book_info(name,author="未知作者",price="30"):
    print(f"书名:{name}")
    print(f"作者：{author}")
    print(f"价格：{price}")
book_info("python入门")
book_info("python进阶","张老师")
book_info("python实战","李老师","30")