# # 定义有内容的列表
# list1 = [34, 56, 21, 56, 11]
# list2 = ['北京', '尚硅谷', '你好啊']
# list3 = [23, '尚硅谷', True, None]
# list4 = [23, '尚硅谷', True, None, [100, 200, 300]]
# # 定义空列表（列表中的数据，后期会通过特定写法填充）
# list5 = []
# list6 = list()
#
# list1.insert(2,100,)
#
# for index,item in enumerate(list1):
#     print(index,item)
#
# print(list1, type(list1))
# print(list2, type(list2))
# print(list3, type(list3))
# print(list4, type(list4))
# print(list5, type(list5))
# print(list6, type(list6))

# list1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# for inner_list in list1:
#     print(inner_list, type(inner_list),end='\t')
#
# list1.clear()
# print(list1,len(list1),type(list1))

# msg=input('请输入内容：')
# if msg==msg[::-1]:
#     print('是回文')
# else:
#     print('不是回文')
# str1="hello world"
#
# print(str1.find("world"))  # 6（返回索引，不存在返回-1）
# print(str1.replace("world", "python"))  # "hello python"
# print(str1.count('o', 0, 5))

# 直接创建
dict1 = {"name": "limei", "age": 18, "gender": "female"}
# 空字典
# empty_dict = dict()
empty_dict = {}
# 关键字创建
dict2 = dict(name="wanglei", age=20)
# 列表转字典
dict3 = dict([("name", "yangmeimei"), ("age", 22)])
# 字典推导式
square_dict = {x: x**2 for x in range(4)}  # {0:0, 1:1, 2:4, 3:9}

# print(dict1['name'])
# print(dict1.get("name"))
# print(dict1.get("address","没有该键值"))

for key in dict1.keys():
    print(key, dict1[key])

for key in dict1:
    print(key, dict1[key])