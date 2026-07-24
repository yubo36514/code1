import math_tools
import math

# 浏览math成员
print(dir(math))
for item in dir(math):
    print(item)

print('='*20)
# 查看模块的所有成员（返回字符串列表）
members = dir(math_tools)
print("math_tools模块成员：")
for member in members:
    if not member.startswith("_"):  # 过滤私有成员
        print(f"  {member}")