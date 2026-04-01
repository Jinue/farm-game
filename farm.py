#农夫小鼠第一版

#初始数据条
player_name = "农夫小鼠"

day = 1



player = {
    "gold": 50,
    "time_spent": 0,
    "energy": 100,            #每天的体力
    "current_hour": 8,        #从早上八点开始
    "inventory": [                              # 背包
        {"name": "胡萝卜", "count": 0, "price": 10},
        {"name": "土豆",   "count": 0, "price": 15},
    ]
}

def harvest(player):
    if player["energy"] >= 20:
        choice = int(input("种什么？0.胡萝卜 1.土豆："))  #等待用户输入选择
        player["inventory"][choice]["count"] += 1
        player["energy"] = player["energy"] - 20
        player["time_spent"] = player["time_spent"] + 1
        player["current_hour"] = 8 + player["time_spent"]
        if choice == 0:
            print("你种了一根胡萝卜！")

        else:
            print("你种了一颗土豆")


    else:
        print("体力不够，种不了！")

def sell(player):
    choice = int(input("卖什么？0.胡萝卜 1.土豆："))

    if player["inventory"][choice]["count"] > 0:
        earned = player["inventory"][choice]["count"] * player["inventory"][choice]["price"]
        print("卖出了" + str(player["inventory"][choice]["count"]) + "个" + player["inventory"][choice]["name"] + "，获得" + str(earned) + "金币！")
        player["gold"] = player["gold"] + earned
        player["inventory"][choice]["count"] = 0
        player["time_spent"] = player["time_spent"] + 1
        player["current_hour"] = 8 + player["time_spent"]
    else:
        print("你没有这种作物可以卖！")

def rest(player):
    player["energy"] = player["energy"] + 10
    player["time_spent"] = player["time_spent"] + 1
    player["current_hour"] = 8 + player["time_spent"]
    print("休息了一会儿，体力恢复！")

def show_inventory(player):
    print("\n--- 背包 ---")
    for item in player["inventory"]:
        print(item["name"] + "：" + str(item["count"]) + "个")
    print("------------")

print("欢迎来到" + player_name + "的农场")
print("今天是第" + str(day) + "天，你有" + str(player["gold"]) + "枚金币")
print("————————————————————————")

#游戏主要循环

while day <= 3:         # 先玩3天，看看效果
  print("\n早上好！现在是第" + str(day) + "天")
  while player["current_hour"] <= 22:

    print("现在是" + str(player["current_hour"]) + "点")
    show_inventory(player)
    print("体力：" + str(player["energy"]) + "  金币：" + str(player["gold"]) )
    print("你想做什么？")
    print("1. 种植（消耗20体力）")
    print("2. 售卖（不消耗体力）")
    print("3. 休息（恢复10体力）")

    action = input("输入数字选择：")   # 等待玩家输入

    if action == "1":
        harvest(player)

    elif action == "2":
        sell(player)

    elif action == "3":
        rest(player)

    else:
        print("没有这个选项，请输入1、2或3")



  # 每次行动后，天数+1
  player["current_hour"] = 8
  player["time_spent"] = 0
  player["永雏塔菲"] = 0
  day = day + 1
  print("----------------------------")

print("\n3天过去了！")
print("最终金币：" + str(player["gold"]))
print("游戏结束")
