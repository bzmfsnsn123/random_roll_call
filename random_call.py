import random
import os
FILE_NAME="name_list.txt"

def load_name():
    name_list = []
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME,"w",encoding="utf-8"):
            pass

        default_names=["张三","李四","王五","赵六"]
        with open(FILE_NAME,"w",encoding="utf-8") as f:
            for name in default_names:
                f.write(name+"\n")

    with open(FILE_NAME,"r",encoding="utf-8") as f:
        for line in f.readlines():
            name=line.strip()
            if name:
                name_list.append(name)
    return name_list

def save_name(names):
    with open(FILE_NAME,"w",encoding="utf-8") as f:
        for name in names:
            f.write(name+"\n")

def roll_call():
    name_list=load_name()
    original_list=name_list.copy()

    print("=====随机点名抽签器=====")
    print("功能选项：")
    print("1.单人随机点名")
    print("2.批量抽取多人")
    print("3.重置全部名单")
    print("4.手动添加新名字")
    print("0.退出程序")
    while True:
        try:
            choices=int(input("\n👋请输入功能序号："))
        except ValueError:
            print("❌输入错误！必须输入合法数字")
            continue
        if choices==1:
            if len(name_list)==0:
                print("❌名单为空，请重置")
            else:
                selected_name=random.choice(name_list)
                print(f"🎉本次抽到：{selected_name}")
        elif choices==2:
            if len(name_list) == 0:
                print("❌名单为空，请重置")
            else:
                num=int(input(f"当前剩余人数{len(name_list)}人，请输入本次要抽取的人数："))
                if num<=0 or num>len(name_list):
                    print(f"❌输入数字非法，范围为1-{len(name_list)}")
                else:
                    selected_name=random.sample(name_list,num)
                    print(f"🎉本次抽到{num}人：{selected_name}")
                    for name in selected_name:
                        name_list.remove(name)
                        print(f"👀剩余未点名人数：{len(name_list)}")
        elif choices==3:
            name_list=original_list.copy()
            print("✅名单已重置，所有人均可重新抽取！")

        elif choices==4:
            new_name=input("请输入要添加的姓名：").strip()
            if new_name=="":
                print("❌姓名不能为空!")
            elif new_name in name_list:
                print("❌名字已经在名单里了哦")
            else:
                name_list.append(new_name)
                original_list.append(new_name)
                save_name(original_list)
                print(f"✅添加成功{new_name},当前总人数为{len(name_list)}")
        elif choices==0:
            print("程序退出，再见👋")
            break

if __name__=="__main__":
    roll_call()

