class Person:
    def __init__(self, name, age):
        self.name = name  # 公开属性
        self.__age = age  # 私有属性

    # 提供公开接口访问私有属性
    def get_age(self):
        return self.__age

    # 提供公开接口修改私有属性
    def set_age(self, new_age):
        if 0 < new_age < 120:  # 增加逻辑校验
            self.__age = new_age
        else:
            print("年龄输入无效")

p = Person("张三", 18)
print(p.name)  # 输出：张三（公开属性可直接访问）
print(p.get_age())  # 输出：18（通过接口访问私有属性）

p.set_age(20)
print(p.get_age())  # 输出：20（通过接口修改私有属性）

print(p.__age)  # 报错：AttributeError（外部无法直接访问私有属性）