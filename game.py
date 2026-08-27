#!/usr/bin/env python3
"""
猜数字游戏模块
实现一个简单的命令行猜数字游戏
"""

import random


def check_guess(secret: int, guess: int) -> str:
    """
    检查猜测结果
    
    Args:
        secret: 秘密数字
        guess: 用户猜测的数字
        
    Returns:
        'correct' - 猜对了
        'too low' - 猜小了
        'too high' - 猜大了
    """
    if guess == secret:
        return 'correct'
    elif guess < secret:
        return 'too low'
    else:
        return 'too high'


def generate_secret() -> int:
    """
    生成 1 到 10 之间的随机整数
    
    Returns:
        1 到 10 之间的随机整数
    """
    return random.randint(1, 10)


def main() -> None:
    """
    游戏主函数 - 命令行入口点
    
    流程：
    1. 生成秘密数字
    2. 提示用户猜测
    3. 检查猜测结果
    4. 提供反馈直到猜对
    """
    print("欢迎来到猜数字游戏！")
    print("我已经想好了一个 1 到 10 之间的数字。")
    print("看看你能不能猜对！")
    
    secret = generate_secret()
    attempts = 0
    
    while True:
        try:
            guess_input = input("请输入你的猜测 (1-10): ").strip()
            guess = int(guess_input)
            
            if guess < 1 or guess > 10:
                print("请输入 1 到 10 之间的数字！")
                continue
                
            attempts += 1
            result = check_guess(secret, guess)
            
            if result == 'correct':
                print(f"恭喜！你猜对了！")
                print(f"你用了 {attempts} 次尝试。")
                break
            elif result == 'too low':
                print("太小了！再试一次。")
            else:  # 'too high'
                print("太大了！再试一次。")
                
        except ValueError:
            print("请输入有效的数字！")
        except KeyboardInterrupt:
            print("\n游戏结束。")
            break
        except EOFError:
            print("\n游戏结束。")
            break


if __name__ == "__main__":
    main()