import random

def guess_number_game():
    """猜数字游戏主函数"""
    # 选择游戏难度
    print("请选择游戏难度：")
    print("1 = 简单模式（1到100）")
    print("2 = 困难模式（1到200）")
    
    while True:
        try:
            difficulty = int(input("请输入你的选择（1或2）: "))
            if difficulty == 1:
                max_number = 100  # 简单模式：范围1到100
                break
            elif difficulty == 2:
                max_number = 200  # 困难模式：范围1到200
                break
            else:
                print("请输入1或2进行选择！")
        except ValueError:
            print("请输入有效的数字！")
    
    # 1. 在1到max_number之间随机生成一个数字
    target_number = random.randint(1, max_number)
    
    # 记录玩家猜测次数
    guess_count = 0
    
    # 2. 提示玩家开始游戏
    print(f"我想到了一个1到{max_number}之间的数字，你猜是多少？")
    
    while True:
        try:
            # 获取玩家输入
            guess = int(input("请输入你的猜测: "))
            guess_count += 1  # 每次猜测，计数器加1
            
            # 3. 判断猜测结果
            if guess < 1 or guess > max_number:
                print(f"请输入1到{max_number}之间的数字！")
            elif guess > target_number:
                print("太大了，再试试！")
            elif guess < target_number:
                print("太小了，再试试！")
            else:
                # 4. 猜对了，统计次数并结束
                print(f"恭喜你猜对了！答案就是{target_number}。")
                print(f"你一共猜了{guess_count}次。")
                break
                
        except ValueError:
            # 处理非数字输入
            print("请输入有效的整数！")

# 程序入口
if __name__ == "__main__":
    guess_number_game()
