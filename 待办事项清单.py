#巩固运用字典 + JSON + 异常处理的技能

import json
import os

# -------------------------
# 1. 加载数据（带异常处理）
# -------------------------
def load_todos():
    if not os.path.exists("todos.json"):
        return {}  # 文件不存在，返回空字典

    try:
        with open("todos.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("⚠️ 警告：todos.json 文件损坏，已重置为空列表")
        return {}
    except Exception as e:
        print(f"⚠️ 读取文件时出错：{e}")
        return {}


# -------------------------
# 2. 保存数据（带异常处理）
# -------------------------
def save_todos(todos):
    try:
        with open("todos.json", "w", encoding="utf-8") as f:
            json.dump(todos, f, ensure_ascii=False, indent=4)
    except Exception as e:
        print(f"⚠️ 保存文件时出错：{e}")


# -------------------------
# 3. 添加待办
# -------------------------
def add_todo(todos):
    task = input("请输入待办事项内容：").strip()
    if not task:
        print("❌ 内容不能为空")
        return

    todos[task] = {"done": False}
    print(f"✅ 已添加：{task}")


# -------------------------
# 4. 完成待办
# -------------------------
def complete_todo(todos):
    task = input("请输入要完成的待办事项：").strip()
    if task not in todos:
        print("❌ 未找到该待办")
        return

    todos[task]["done"] = True
    print(f"🎉 已完成：{task}")


# -------------------------
# 5. 查看清单
# -------------------------
def show_todos(todos):
    if not todos:
        print("📭 清单为空")
        return

    print("\n📌 当前待办清单：")
    for task, info in todos.items():
        status = "✔️ 已完成" if info["done"] else "⏳ 未完成"
        print(f"- {task} —— {status}")
    print()


# -------------------------
# 6. 主程序循环
# -------------------------
def main():
    todos = load_todos()

    while True:
        print("\n====== 待办事项清单 ======")
        print("1. 添加待办")
        print("2. 完成待办")
        print("3. 查看清单")
        print("4. 退出程序")
        print("==========================")

        choice = input("请选择操作：").strip()

        if choice == "1":
            add_todo(todos)
        elif choice == "2":
            complete_todo(todos)
        elif choice == "3":
            show_todos(todos)
        elif choice == "4":
            save_todos(todos)
            print("💾 已保存，程序退出")
            break
        else:
            print("❌ 输入无效，请重新选择")


if __name__ == "__main__":
    main()
