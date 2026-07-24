class Student:
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # 私有属性

    # getter 获取私有属性
    def get_age(self):
        # 可以加额外逻辑：日志、权限、数据加工
        print("执行getter，读取年龄")
        return self.__age

    # setter 修改私有属性
    def set_age(self, new_age):
        # 在校验器拦截非法数据
        if not isinstance(new_age, int):
            print("年龄必须是整数！")
            return
        if new_age < 0 or new_age > 120:
            print("年龄范围0~120，修改失败")
            return
        # 合法才赋值
        print(f"执行setter，年龄修改为{new_age}")
        self.__age = new_age


# 调用
stu = Student("小明", 16)

# getter 读取
st = stu.get_age()
print(st)

# setter 修改
stu.set_age(18)
print(stu.get_age())

# 非法数据测试
stu.set_age(200)
stu.set_age("二十")
