#重写 Week2 项目 2：JSON 配置文件读写器
#读取一个 config.json（含用户偏好设置，如主题、语言、字体大小）
#命令行让用户修改任意一个设置
#修改后保存回 config.json
#加入数据验证（比如字体大小必须在 8-32 之间）

import json
from pathlib import Path

CONFIG_PATH = Path("config.json")


def load_config(path: Path) -> dict:
    """读取配置文件，如果不存在则创建默认配置。"""
    if not path.exists():
        # 默认配置
        default_config = {
            "theme": "light",
            "language": "en",
            "font_size": 14
        }
        save_config(path, default_config)
        return default_config

    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_config(path: Path, config: dict) -> None:
    """把配置写回到 JSON 文件。"""
    with path.open("w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)


def validate_config_key(key: str, value: str, config: dict):
    """
    根据 key 验证并转换用户输入的 value。
    返回转换后的值，如果不合法则抛出 ValueError。
    """
    if key == "theme":
        # 允许的主题
        allowed_themes = ["light", "dark"]
        if value not in allowed_themes:
            raise ValueError(f"主题必须是 {allowed_themes} 之一。")
        return value

    elif key == "language":
        # 简单示例：只允许两种语言
        allowed_languages = ["en", "zh-CN"]
        if value not in allowed_languages:
            raise ValueError(f"语言必须是 {allowed_languages} 之一。")
        return value

    elif key == "font_size":
        # 字体大小必须是数字，并且在 8-32 之间
        try:
            size = int(value)
        except ValueError:
            raise ValueError("字体大小必须是整数。")

        if not (8 <= size <= 32):
            raise ValueError("字体大小必须在 8-32 之间。")
        return size

    else:
        # 未知的 key，不允许修改
        raise ValueError(f"不支持修改的配置项：{key}")


def main():
    # 1. 读取配置
    config = load_config(CONFIG_PATH)

    print("当前配置：")
    for k, v in config.items():
        print(f"  {k}: {v}")

    print("\n可修改的配置项：theme, language, font_size")
    key = input("请输入要修改的配置项名称：").strip()

    if key not in config:
        print(f"配置项 '{key}' 不存在。")
        return

    new_value_raw = input(f"请输入新的值（当前值：{config[key]}）：").strip()

    try:
        # 2. 验证并转换用户输入
        new_value = validate_config_key(key, new_value_raw, config)
    except ValueError as e:
        print(f"输入无效：{e}")
        return

    # 3. 更新配置并保存
    config[key] = new_value
    save_config(CONFIG_PATH, config)

    print("\n修改已保存！新的配置：")
    for k, v in config.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
