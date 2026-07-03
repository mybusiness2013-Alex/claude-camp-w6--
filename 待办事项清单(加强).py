#待办事项清单（含删除、修改、优先级、截止日期）

import json
import os
from datetime import datetime

# -------------------------
# 1. 加载数据
# -------------------------
def load_todos():
    if not os.path.exists("todos.json"):
        return {}

    try:
        with open("todos.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("⚠️ 文件损坏，已重置为空")
        return {}
    except Exception as e:
        print(f"⚠️ 读取错误：{e}")
        return {}


# -------------------------
# 2. 保存数据
# -------------------------
def save_todos(todos):
    try:
        with open("todos.json", "w", encoding="utf-8") as f:
            json.dump(todos, f, ensure_ascii=False, indent=4)
    except Exception as e:
        print(f"⚠️ 保存错误：{e}")


# -------------------------
# 3. 添加待办
# -------------------------
def add_todo(todos):
    task = input("请输入待办内容：").strip()
    if not task:
        print("❌ 内容不能为空")
        return

    priority = input("请输入优先级（高/中/低）：").strip()
    if priority not in ["高", "中", "低"]:
        priority = "中"

    deadline = input("请输入截止日期（格式：YYYY-MM-DD，可空）：").strip()
    if deadline:
        try:
            datetime.strptime(deadline, "%Y-%m-%d")
        except ValueError:
            print("❌ 日期格式错误，已设为空")
            deadline = ""

    todos[task] = {"done": False, "priority": priority, "deadline": deadline}
    print(f"✅ 已添加：{task}")


# -------------------------
# 4. 删除待办
# -------------------------
def delete_todo(todos):
    task = input("请输入要删除的待办：").strip()
    if task not in todos:
        print("❌ 未找到该待办")
        return

    del todos[task]
    print(f"🗑️ 已删除：{task}")


# -------------------------
# 5. 修改待办内容
# -------------------------
def edit_todo(todos):
    task = input("请输入要修改的待办：").strip()
    if task not in todos:
        print("❌ 未找到该待办")
        return

    new_task = input("请输入新的内容（留空则不改）：").strip()
    new_priority = input("新的优先级（高/中/低，留空不改）：").strip()
    new_deadline = input("新的截止日期（YYYY-MM-DD，留空不改）：").strip()

    # 修改任务名
    if new_task:
        todos[new_task] = todos.pop(task)
        task = new_task

    # 修改优先级
    if new_priority in ["高", "中", "低"]:
        todos[task]["priority"] = new_priority

    # 修改截止日期
    if new_deadline:
        try:
            datetime.strptime(new_deadline, "%Y-%m-%d")
            todos[task]["deadline"] = new_deadline
        except ValueError:
            print("❌ 日期格式错误，未修改")

    print(f"✏️ 已修改：{task}")


# -------------------------
# 6. 完成待办
# -------------------------
def complete_todo(todos):
    task = input("请输入要完成的待办：").strip()
    if task not in todos:
        print("❌ 未找到该待办")
        return

    todos[task]["done"] = True
    print(f"🎉 已完成：{task}")


# -------------------------
# 7. 显示待办（自动排序）
# -------------------------
def show_todos(todos):
    if not todos:
        print("📭 清单为空")
        return

    print("\n📌 当前待办清单（按优先级 + 截止日期排序）：")

    # 排序规则：优先级 > 截止日期
    priority_order = {"高": 1, "中": 2, "低": 3}

    sorted_items = sorted(
        todos.items(),
        key=lambda item: (
            priority_order[item[1]["priority"]],
            item[1]["deadline"] if item[1]["deadline"] else "9999-99-99"
        )
    )

    for task, info in sorted_items:
        status = "✔️ 已完成" if info["done"] else "⏳ 未完成"
        print(f"- {task} | {status} | 优先级：{info['priority']} | 截止：{info['deadline'] or '无'}")
    print()


# -------------------------
# 8. 主程序
# -------------------------
def main():
    todos = load_todos()

    while True:
        print("\n====== 待办事项清单 ======")
        print("1. 添加待办")
        print("2. 删除待办")
        print("3. 修改待办")
        print("4. 完成待办")
        print("5. 查看清单")
        print("6. 退出程序")
        print("==========================")

        choice = input("请选择操作：").strip()

        if choice == "1":
            add_todo(todos)
        elif choice == "2":
            delete_todo(todos)
        elif choice == "3":
            edit_todo(todos)
        elif choice == "4":
            complete_todo(todos)
        elif choice == "5":
            show_todos(todos)
        elif choice == "6":
            save_todos(todos)
            print("💾 已保存，程序退出")
            break
        else:
            print("❌ 输入无效，请重新选择")


if __name__ == "__main__":
    main()
