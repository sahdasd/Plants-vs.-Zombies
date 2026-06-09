import pygame
import json
import os
import random
import Dome.PublicVariable as pv
from Level.level import *


def Get_Card():
    _,_,_,_,card_slot = load_uid_number()
    if card_slot <= 6:
        with open("Level/Card_slot_two.json", 'r', encoding='utf-8') as f:
            config = json.load(f)
        all_slots = config['transfrom']
        # 根据卡槽数量截取对应数量的坐标
        slots = all_slots[:card_slot] if card_slot <= len(all_slots) else all_slots
    else:
        with open("Level/Card_slot.json", 'r', encoding='utf-8') as f:
            config = json.load(f)
        all_slots = config['transfrom']
        # 根据卡槽数量截取对应数量的坐标
        slots = all_slots[:card_slot] if card_slot <= len(all_slots) else all_slots
    # 给每个卡槽初始化 Card_slot 为空字符串（后面再填植物名）
    for slot in slots:
        slot["Card_slot"] = ""
    
    return slots

# ========== 1. 加载图片帧的函数 ==========
def load_frames_Plants(start, end, folder):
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
def build_frames():
    # 1. 读取植物配置
    with open("Dome/PlantAnimation.json", "r", encoding="utf-8") as f:
        plant_config = json.load(f)

    # 2. 根据当前点击的格子找到植物名（如果没有种植物，则 plant_name 为 None）
    plant_name = None

    with open("User/Plants_Transfrom.json", "r", encoding="utf-8") as f:
        config = json.load(f)

    grass_slots = config["Transfrom_Grass"]
    for slot in grass_slots:
        plant_name = slot["Name"]

    # 如果格子没种植物或者植物名不在配置中，返回空字典
    if not plant_name or plant_name not in plant_config:
        return {}

    # 3. 获取该植物的动画段列表
    animations = plant_config[plant_name]["Animations"]

    # 4. 加载所有动画段
    frames = {plant_name: {}}
    for anim in animations:                    # anim 是一个字典，如 {"Animation":"Standby","start":1,...}
        anim_name = anim["Animation"]          # 注意：JSON中键是 "Animation"
        start = anim["start"]
        end = anim["end"]
        address = anim["address"]
        frames[plant_name][anim_name] = load_frames_Plants(start, end, address)

    return frames

def load_all_plant_frames(json_path="Dome/PlantAnimation.json"):
    """返回 {植物名: {动画名: [Surface, ...]}}"""
    with open(json_path, "r", encoding="utf-8") as f:
        plant_config = json.load(f)

    all_frames = {}
    for plant_name, plant_data in plant_config.items():
        animations = plant_data.get("Animations", [])
        if not animations:
            continue
        all_frames[plant_name] = {}
        for anim in animations:
            anim_name = anim["Animation"]          # 例如 "Standby"
            start = anim["start"]
            end = anim["end"]
            address = anim["address"]
            # 使用你已有的 load_frames_Plants
            all_frames[plant_name][anim_name] = load_frames_Plants(start, end, address)
    return all_frames

def create_plant_instance(plant_type, x, y, frames_dict):
    anim_dict = frames_dict.get(plant_type, {})
    # 优先取 Standby 动画，没有则取第一个可用动画
    frame_list = anim_dict.get("Standby", list(anim_dict.values())[0] if anim_dict else [])

    plant = {
        "type": plant_type,
        "frames": frame_list,
        "frame_index": random.randint(0, len(frame_list) - 1) if frame_list else 0,
        "last_update": pygame.time.get_ticks(),
        "x": x,
        "y": y
    }
    return plant

def load_all_plants(grass_slots, frames_dict):
    plants = []
    for slot in grass_slots:
        name = slot.get("Name")
        if not name or name == "null":
            continue
        verts = slot.get("Transfrom")
        if not verts:
            continue
        x, y = verts[0][0], verts[0][1]   # 左上角
        plant = create_plant_instance(name, x, y, frames_dict)
        plants.append(plant)
    return plants

def plant_on_grass(selected_plant, target_slot):
    """
    selected_plant: 植物名字符串，如 "Peashooter"
    target_slot: 草坪格子字典，包含 "Transfrom" 和 "Name"
    """
    # 创建植物实例
    new_plant = create_plant_instance(
        selected_plant,
        target_slot["Transfrom"][0][0],  # 格子左上角 X
        target_slot["Transfrom"][0][1],  # 格子左上角 Y
        pv.plant_frames                   # 从公共变量取帧字典
    )
    # 加入植物列表
    pv.plants.append(new_plant)

    # 更新草坪数据
    target_slot["Name"] = selected_plant


