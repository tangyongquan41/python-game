#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python游戏示例
作者: tangyongquan41
"""

def main():
    print("欢迎来到Python游戏!")
    print("这是一个简单的游戏示例")
    
    # 简单的猦数字游戏
    import random
    
    secret_number = random.randint(1, 100)
    attempts = 0
    
    print("我想了一个1到100之间的数字，你能猬对吗？")
    
    while True:
        try:
            guess = int(input("请输入你的猬测: "))
            attempts += 1
            
            if guess < secret_number:
                print("太小了！再试试看")
            elif guess > secret_number:
                print("太大了！再试试看")
            else:
                print(f"恭喜你！你用了{attempts}次就猬对了！")
                break
        except ValueError:
            print("请输入一个有效的数字！")

if __name__ == "__main__":
    main()