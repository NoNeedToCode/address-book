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
name=[]
gender=[]
old=[]
phone_number=[]
home_address=[]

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
    name.append(Name)
    Gender=Genderx()
    gender.append(Gender)
    Old=Oldx()
    old.append(Old)
    Phone_number=input("电话号码：")
    phone_number.append(Phone_number)
    Home_address=input("家庭住址：")
    home_address.append(Home_address)
    print(name)

# 删除联系人
def remove_contact(index):
    name.pop(index)
    gender.pop(index)
    old.pop(index)
    phone_number.pop(index)
    home_address.pop(index)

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
        print(name)
        all()

    # 显示联系人
    if b=="2":
        if int(len(name))==0:
            print("暂无")
            all()
        else:
            for i in range(0,len(name)):
                print("姓名：",name[i],"\t性别：",gender[i],"\t年龄：",old[i],"\t电话号码：",phone_number[i],"\t家庭住址：",home_address[i])
            all()
    
    # 删除联系人
    if b=="3":
        Delete=input("请输入姓名：")
        c=0
        for i in range(len(name)-1,-1,-1):
            if name[i]==Delete:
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
        for i in range(len(name)-1,-1,-1):
            if name[i]==Search:
                print("姓名：",name[i],"\t性别：",gender[i],"\t年龄：",old[i],"\t电话号码：",phone_number[i],"\t家庭住址：",home_address[i])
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
        for i in range(len(name)-1,-1,-1):
            if name[i]==Delete:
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
        name.clear()
        gender.clear()
        old.clear()
        phone_number.clear()
        home_address.clear()
        print("已全部删除。")
        all()
all()
