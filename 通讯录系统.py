# 主框架
def frame():
    return input("""1、添加联系人
2、显示联系人
3、删除联系人
4、查找联系人
5、修改联系人
6、清空联系人
0、退出通讯录
>>>""")

contacts = []
class contact:
    def __init__(self,name,gender,old,phone_number,home_address):
        self.name=name
        self.gender=gender
        self.old=old
        self.phone_number=phone_number
        self.home_address=home_address

# 性别
def Genderx():
    a=input("性别：\n1-男\n2-女\n")
    if a=="1":
        return "男"
    elif a=="2":
        return "女"
    else:
        print("输入有误，请重新输入。")
        return Genderx()

# 年龄
def Oldx():
    a=input("年龄：")
    b=0
    for i in range(0,200):
        i=f"{i}"
        if a==i:
            b+=1
    if b==1:
        return a
    else:
        print("输入有误，请重新输入。")
        return Oldx()

# 输入数字判断
def start(a=0):
    b=frame()
    for i in range(0,7):
        i=f"{i}"  # 数据类型转换 input输入为字符
        if i ==b:
            a+=1
    if a==0:
        print("输入有误，请重新输入。")
        return start(a=0)
    else:
        return b

# 添加联系人
def add_contact():
    Name=input("姓名：")
    Gender=Genderx()
    Old=Oldx()
    Phone_number=input("电话号码：")
    Home_address=input("家庭住址：")
    contacts.append(contact(Name,Gender,Old,Phone_number,Home_address))

# 删除联系人
def remove_contact(index):
    contacts.pop(index)

# 显示联系人
def show_contact(index):
    print("姓名：",contacts[index].name,
    "\t性别：",contacts[index].gender,
    "\t年龄：",contacts[index].old,
    "\t电话号码：",contacts[index].phone_number,
    "\t家庭住址：",contacts[index].home_address)

# 总循环
def all():
    b=start()

    # 退出通讯录
    if b=="0":
        quit()
    
    # 添加联系人
    if b=="1":
        add_contact()
        print("添加完成")
        all()

    # 显示联系人
    if b=="2":
        if int(len(contacts))==0:
            print("暂无")
            all()
        else:
            for i in range(0,len(contacts)):
                show_contact(i)
            all()

    # 删除联系人
    if b=="3":
        Delete=input("请输入姓名：")
        c=0
        for i in range(len(contacts)-1,-1,-1):
            if contacts[i].name==Delete:
                remove_contact(i)
                c+=1
        if c!=0:
            print("删除已完成。")
            all()
        else:
            print("查无此人。")
            all()
    
    # 查找联系人
    if b=="4":
        Search=input("请输入姓名：")
        c=0
        for i in range(len(contacts)-1,-1,-1):
            if contacts[i].name==Search:
                show_contact(i)
                c+=1
        if c!=0:
            all()
        else:  
            print("查无此人。")
            all()
    
    # 修改联系人
    if b=="5":
        Delete=input("请输入姓名：")
        c=0
        index=0
        for i in range(len(contacts)-1,-1,-1):
            if contacts[i].name==Delete:
                c+=1
                index=i
        if c==0:
            print("查无此人。")
            all()
        elif c==1:
            remove_contact(index)
            add_contact()
            print("添加完成。")
            all()
        else:
            print("存在同名联系人，暂时无法修改")
            all()

    # 清空联系人
    if b=="6":
        contacts.clear()
        print("已全部删除。")
        all()
all()
