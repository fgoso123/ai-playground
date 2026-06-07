#!/usr/bin/env python3
"""
Hello AI - 我的第一个AI脚本
用AI生成的简单问候程序
"""

import random
from datetime import datetime

def get_greeting():
    """根据时间生成问候语"""
    hour = datetime.now().hour
    
    if hour < 6:
        return "夜深了，还在学习AI吗？🌙"
    elif hour < 12:
        return "早上好！新的一天，新的AI探索 ☀️"
    elif hour < 18:
        return "下午好！继续你的AI之旅 🚀"
    else:
        return "晚上好！复盘今天的AI学习 📚"

def get_ai_tip():
    """随机AI小贴士"""
    tips = [
        "提示：好的prompt是AI编程的关键",
        "提示：让AI解释代码比直接复制更有价值",
        "提示：AI是工具，思考是你的超能力",
        "提示：多问'为什么'，少问'怎么做'",
        "提示：错误是最好的学习机会",
    ]
    return random.choice(tips)

def main():
    print("=" * 50)
    print("🤖 Hello AI World!")
    print("=" * 50)
    print()
    print(get_greeting())
    print()
    print("💡 " + get_ai_tip())
    print()
    print("这是用AI生成的代码，也是你AI旅程的起点。")
    print("=" * 50)

if __name__ == "__main__":
    main()
