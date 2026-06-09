import importlib

import pygame

import json

from Dome.Music import *

try:
    with open("User/User.json", "r") as f:
        data = json.load(f)
        # 用户列表
        user_list = data["User"]
        # 第一个用户
        first_user = user_list[0]
        uid = first_user["id"]
        name = first_user["Name"]
        level = first_user["level"]
        plants = first_user["Plants"]
        card_slot = first_user["Card_slot"]
except (FileNotFoundError, json.JSONDecodeError, IndexError, KeyError):
    uid = 1
    name = None
    level = 0
    plants = 0
    card_slot = 0

def load_uid_number():
    try:
        with open("User/User.json", "r") as f:
            data = json.load(f)
            # 用户列表
            user_list = data["User"]
            # 第一个用户
            first_user = user_list[0]
            uid = first_user["id"]
            name = first_user["Name"]
            level = first_user["level"]
            plants = first_user["Plants"]
            card_slot = first_user["Card_slot"]
            return uid, name, level, plants, card_slot
    except (FileNotFoundError, json.JSONDecodeError, IndexError, KeyError):
        uid = 1
        name = None
        level = 0
        plants = 0
        card_slot = 0
        return uid, name, level, plants, card_slot

def load_level_number():
    try:
        with open("User/User.json", "r") as f:
            data = json.load(f)
        return data["User"][0]["level"]
    except (FileNotFoundError, json.JSONDecodeError):
        return 0
    
def start_level(window):
    level = load_level_number()

    try:
        # 关键步骤1：动态导入模块，字符串 f"Level.level_{level}" 就是模块名
        module = importlib.import_module(f"Level.level_{level}")
        # 关键步骤2：从模块里取出对应的函数
        func = getattr(module, f"Level_{level + 1}")
        # 关键步骤3：调用函数，传入窗口对象
        func(window)
    except ModuleNotFoundError:
        # 退出pygame
        pygame.quit()
        # 退出程序
        exit()

def draw_nine_patch(surface, image, target_rect, border):
    # """
    # surface: 目标绘制 Surface（如 window）
    # image:   原始图片 Surface
    # target_rect: 目标位置和大小 (pygame.Rect 或 (x, y, w, h))
    # border:  (left, top, right, bottom) 四个方向不可拉伸的边框宽度
    # """
    l, t, r, b = border
    w, h = image.get_size()
    x, y, tw, th = target_rect

    # 目标区域小于原图时直接整体缩放
    if tw < w or th < h:
        scaled = pygame.transform.scale(image, (tw, th))
        surface.blit(scaled, (x, y))
        return

    # 切原图
    # 四角
    top_left = image.subsurface((0, 0, l, t))
    top_right = image.subsurface((w - r, 0, r, t))
    bottom_left = image.subsurface((0, h - b, l, b))
    bottom_right = image.subsurface((w - r, h - b, r, b))
    # 四边（不含角）
    top_center = image.subsurface((l, 0, w - l - r, t))
    bottom_center = image.subsurface((l, h - b, w - l - r, b))
    left_mid = image.subsurface((0, t, l, h - t - b))
    right_mid = image.subsurface((w - r, t, r, h - t - b))
    # 中间
    center = image.subsurface((l, t, w - l - r, h - t - b))

    # 目标拉伸后的中间区域宽高
    mw = tw - l - r
    mh = th - t - b

    # 画四角（不缩放）
    surface.blit(top_left, (x, y))
    surface.blit(top_right, (x + tw - r, y))
    surface.blit(bottom_left, (x, y + th - b))
    surface.blit(bottom_right, (x + tw - r, y + th - b))

    # 画上下边（水平拉伸）
    surface.blit(pygame.transform.scale(top_center, (mw, t)), (x + l, y))
    surface.blit(pygame.transform.scale(bottom_center, (mw, b)), (x + l, y + th - b))

    # 画左右边（垂直拉伸）
    surface.blit(pygame.transform.scale(left_mid, (l, mh)), (x, y + t))
    surface.blit(pygame.transform.scale(right_mid, (r, mh)), (x + tw - r, y + t))

    # 画中间（完全拉伸）
    surface.blit(pygame.transform.scale(center, (mw, mh)), (x + l, y + t))
