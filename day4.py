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
def add():
    print(10+20)
def multiply():
    return 10*20
a=add()
b=multiply()
print("结果A:",a)
print("结果B:",b)    
def add(a,b):
    return a+b
result=add(15,25)
print(result)    
def calculate(a,b):
    return a*b
result=calculate(6,7)
print(result)
def check_score(score):
    if score>=90:
       return "优秀"
    elif score>=60:
        return "及格"
    else:
        return "不及格"
result1=check_score(95)
result2=check_score(75)
result3=check_score(60)
print(result1)
print(result2)
print(result3)
def student_info(name,age):
    return name,age
result1,result2=student_info("Tom",18)
print(result1)
print(result2)
def calculate(a,b):
    return a+b,a-b,a*b
result1,result2,result3=calculate(10,5)
print(result1)
print(result2)
print(result3)
def user_info(name,age,city):
    return name,age,city
result1,result2,result3=user_info("Jack",20,"北京")
print(result1)
print(result3)
money=100
def add_money():
    global money
    money=money+50
add_money()
print(money) 
def student_info(name,age,city="北京"):
    print(f"学生信息:")
    print(f"姓名：{name}")
    print(f"年龄：{age}")
    print(f"城市:{city}")
    return name,age 
result1,result2=student_info("Tom",18)
result3,result4=student_info("Jack",20,"上海")
print(result1)
print(result2)
print(result3)
print(result4) 
