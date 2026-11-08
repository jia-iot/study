name="贾某真不假"
age=20
height=1.80
is_student=True
nothing=None
print(type(name))
print(type(age))
print(type(height))

intro="我叫"+name+",今年"+str(age)+"岁。"
print(intro)
intro_new=f"我叫{name},我今年{age}岁,身高{height}米。"
print(intro_new)