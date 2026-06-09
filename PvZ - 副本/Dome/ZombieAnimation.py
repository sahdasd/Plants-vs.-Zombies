import pygame
import math
import os
import json
import random
import Dome.PublicVariable as pv
from Level.level import *
# 读取配置文件，构建 frames 字典

# ========== 1. 加载图片帧的函数 ==========
def load_frames(start, end, folder):
    """
    从 folder 中加载编号为 start 到 end（包含 end）的 PNG 文件。
    返回一个 Surface 列表。
    """
    frames = []
    for i in range(start, end + 1):
        filename = os.path.join(folder, f"{i:05d}.png")
        try:
            img = pygame.image.load(filename).convert_alpha()
        except pygame.error:
            print(f"缺失文件: {filename}，使用占位图")
            img = pygame.Surface((100, 150), pygame.SRCALPHA)
            img.fill((0, 255, 0))
        frames.append(img)
    return frames

# ========== 2. 一次性读取 JSON 并构建全局 frames 字典 ==========
def build_frames(json_path):
    with open(json_path, 'r', encoding='utf-8') as f:
        config = json.load(f)   # config 就是整个 JSON 对象

    frames = {}   # 最终要返回的嵌套字典
    for zombie_type, anim_list in config.items():
        frames[zombie_type] = {}  # 每种僵尸类型一个子字典
        for anim in anim_list:
            anim_name = anim["Animation"]
            start = anim["Start"]
            end = anim["end"]
            address = anim["address"]
            # 加载该动画段的所有帧
            frames[zombie_type][anim_name] = load_frames(start, end, address)
    return frames

# ========== 3. 真正创建全局变量 frames ==========
# 这行代码在模块顶层执行，只运行一次
frames = build_frames("Dome/ZombieAnimation.json")

def level_Zombie():
    level = load_level_number()
    config_path = os.path.join("Level", f"level_{level}.json")
    with open(config_path, 'r', encoding='utf-8') as f:
        level_data = json.load(f)
    return level_data["Zombie"]

def Zombie_Animation():
    zombie_types = level_Zombie()
    # 用来存放每只僵尸的独立数据
    zombies = []

    used_x = []
    min_distance = 100  # 最小水平间距

    # zombie_types 是 ["OrdinaryZombie", ...]
    for index, z_type in enumerate(zombie_types):
        # 获取该类型的动画段字典
        anim_dict = frames[z_type]
        # 随机选择一个动画段（如 "Standby_one"）
        anim_name = random.choice(list(anim_dict.keys()))
        frame_list = anim_dict[anim_name]
        x = random.randint(1000, 1150)
        y = random.randint(50, 300)
        for _ in range(1000):
            if all(abs(x - used) >= min_distance for used in used_x):
                break
            x = random.randint(1000, 1150)
        used_x.append(x)
        zombies.append({
            "index": index,
            "type": z_type,
            "frames": frame_list,
            "frame_index": random.randint(0, len(frame_list)-1),
            # ★ 直接在这里生成位置
            "x": x,
            # ★ 行随机
            "y": random.randint(20, 400)
        })
    return zombies


