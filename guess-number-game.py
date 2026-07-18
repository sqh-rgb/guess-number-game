import random

def guess_number_game():
    """猜数字游戏主函数"""
    # 1. 在1到100之间随机生成一个数字
    target_number = random.randint(1, 100)
    
    # 记录玩家猜测次数
    guess_count = 0
    
    # 2. 提示玩家开始游戏
    print("我想到了一个1到100之间的数字，你猜是多少？")
    
    while True:
        try:
            # 获取玩家输入
            guess = int(input("请输入你的猜测: "))
            guess_count += 1  # 每次猜测，计数器加1
            
            # 3. 判断猜测结果
            if guess < 1 or guess > 100:
                print("请输入1到100之间的数字！")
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
