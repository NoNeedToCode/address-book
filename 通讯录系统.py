def frame():
    return input("""1、添加联系人
2、显示联系人
3、删除联系人
4、查找联系人
5、修改联系人
6、清空联系人
0、退出通讯录
>>>""")
a=0
name=[]
gender=[]
old=[]
phone_number=[]
home_address=[]
def Genderx():
    a=input("性别：\n1-男\n2-女\n")
    if a=="1":
        return "男"
    elif a=="2":
        return "女"
    else:
        print("输入有误，请重新输入。")
        return Genderx()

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



def start(a=0):
    b=frame()
    for i in range(0,7):
        i=f"{i}"
        if i ==b:
            a+=1
    if a==0:
        print("输入有误，请重新输入。")
        return start(a=0)
    else:
        return b
def all(name,gender,old,phone_number,home_address,a):
    b=start()
    if b=="0":
        quit()
    if b=="1":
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
        print("添加完成")
        a+=1
        all(name,gender,old,phone_number,home_address,a)
    if b=="2":
        if int(len(name))==0:
            print("暂无")
            all(name,gender,old,phone_number,home_address,a)
        else:
            for i in range(0,len(name)):
                print("姓名：",name[i],"\t性别：",gender[i],"\t年龄：",old[i],"\t电话号码：",phone_number[i],"\t家庭住址：",home_address[i])
            all(name,gender,old,phone_number,home_address,a)
    if b=="3":
        Delete=input("请输入姓名：")
        c=0
        for i in range(len(name)-1,-1,-1):
            if name[i]==Delete:
                name.pop(i)
                gender.pop(i)
                old.pop(i)
                phone_number.pop(i)
                home_address.pop(i)
                c+=1
                a-=1
        if c==1:
            print("删除已完成。")
            all(name,gender,old,phone_number,home_address,a)
        else:
            print("查无此人。")
            all(name,gender,old,phone_number,home_address,a)
    if b=="4":
        Search=input("请输入姓名：")
        c=0
        for i in range(len(name)-1,-1,-1):
            if name[i]==Search:
                print("姓名：",name[i],"\t性别：",gender[i],"\t年龄：",old[i],"\t电话号码：",phone_number[i],"\t家庭住址：",home_address[i])
                c+=1
        if c!=0:
            all(name,gender,old,phone_number,home_address,a)
        else:
            print("查无此人。")
            all(name,gender,old,phone_number,home_address,a)
    if b=="5":
        Delete=input("请输入姓名：")
        c=0
        for i in range(a-1,-1,-1):
            if name[i]==Delete:
                name.pop(i)
                c+=1
                a-=1
        if c==1:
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
            print("添加完成。")
            a+=1
            all(name,gender,old,phone_number,home_address,a)
        else:
            print("查无此人。")
            all(name,gender,old,phone_number,home_address,a)

    if b=="6":
        name=[]
        gender=[]
        old=[]
        phone_number=[]
        home_address=[]
        print("已全部删除。")
        all(name,gender,old,phone_number,home_address,a)
all(name=[],gender=[],old=[],phone_number=[],home_address=[],a=0)
