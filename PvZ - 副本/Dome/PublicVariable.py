import pygame

import math

# 图片亮度调整函数
def set_brightness(image, value):
    overlay = pygame.Surface(image.get_size(), pygame.SRCALPHA)
    if value < 0:
        overlay.fill((0, 0, 0, abs(value)))
    elif value > 0:
        overlay.fill((255, 255, 255, value))
    result = image.copy()
    result.blit(overlay, (0, 0))
    return result

def point_in_convex_polygon(px, py, vertices):
    """点(px,py)是否在凸多边形内（顶点按顺时针或逆时针排列）"""
    n = len(vertices)
    for i in range(n):
        x1, y1 = vertices[i]
        x2, y2 = vertices[(i + 1) % n]
        # 边向量
        ex, ey = x2 - x1, y2 - y1
        # 点到起点的向量
        vx, vy = px - x1, py - y1
        # 叉积（判断方向）
        cross = ex * vy - ey * vx
        if cross < 0:
            return False
    return True

def italicize(surface, angle=20, bg_color=(0,0,0,0)):
    """
    将表面沿水平方向倾斜，模拟斜体效果。
    surface : 原始文字 Surface（带透明通道）
    angle   : 倾斜角度（度），越大越倾斜，建议 10~30
    bg_color: 背景填充色，默认为完全透明
    返回一个新的 Surface
    """
    width, height = surface.get_size()
    # 计算倾斜导致的额外宽度
    shear = int(abs(math.tan(math.radians(angle))) * height)
    new_width = width + shear
    new_surf = pygame.Surface((new_width, height), pygame.SRCALPHA)
    new_surf.fill(bg_color)

    # 逐行偏移绘制
    for y in range(height):
        # 偏移量与 y 成正比（从上到下偏移增大，形成斜体）
        offset = shear - int((y / height) * shear)
        # 截取该行像素
        row = surface.subsurface((0, y, width, 1))
        new_surf.blit(row, (offset, y))
    return new_surf

Random_number = 0
frame_hand = 0

#页面大小
window_width = 800
window_height = 600

# 场景变量，初始值为"Logo"
scene = "Logo"
start_music_played = True
Choose_Your_Seeds = True
mune_music = False
ready_plant_time = 260

Cloud_center_x, Cloud_center_y = 1050, 1450
# 圆周半径
Cloud_radius = 1450
# 当前角度（弧度）
Cloud_angle = 180
# 角速度（度/帧），越大转得越快
Cloud_speed = 0.02

#Logo_DopCop的大小,位置和亮度信息
Logo_DopCop_Height = 300
#Logo_DopCop的坐标，计算方式是将窗口宽度和高度减去Logo_DopCop的高度，然后除以2，使其居中显示
Logo_DopCop_x = (window_width - Logo_DopCop_Height) // 2
Logo_DopCop_y = (window_height - Logo_DopCop_Height) // 2
#Logo_DopCop的亮度值，范围从-255（完全黑）到255（完全白），0表示原始亮度
Logo_DopCop_Brightness = -255
Logo_Brightness_Chenge_Speed = 5

#Loading_Background_Logo的大小和位置
Loading_Background_Logo_Width = 700
Loading_Background_Logo_Height = 116
Loading_Background_Logo_y = -100
Loading_Background_Logo_Move_Speed = 20
Loading_Background_Logo_x = (window_width - Loading_Background_Logo_Width) // 2

#Loading_Dirt的大小和位置
Loading_Dirt_Width = 330
Loading_Dirt_x = (window_width - Loading_Dirt_Width) // 2

#Loading_Grass的大小和位置
Loading_Grass_Width = 325
Loading_Grass_Home = 0
Loading_Grass_Move_Speed = 1
Loading_Grass_x = (window_width - Loading_Grass_Width - 10) // 2

#Loading_Cop的位置
Loading_Cap_x = 240
Loading_Cap_Height = 73
Loading_Cap_Angle = 360
Loading_Cap_Angle_Speed = 5
Loading_Cap_Proportion = 1
Loading_Cap_Proportion_Speed = 0.002
Loading_Cap_Move_Speed = 0.9

#Day_Background的大小
Day_Background_Height = 1400
Day_Background_Width = 600

Mune_Updown_Height = 80
Mune_Updown_Speed = 5
Mune_Tombstone_Updawn_Height = 600
Mune_Chenge_Time = 600
Mune_Tombstone_Updawn_Speed = 30

Wood_Height_y = -200
Wood_Height_y_one = 0
Wood_Height_y_two = 0

Loading_Mune_Music_Time = 300
evillaugh_Time = 1
Music_Time = 1

clock_time = 0

Loading_Button_transform = [(240, 540), (545, 540), (545, 575), (240, 575)]

Tombstone_Button_Adventure_transform = [(423, 99), (728, 120), (713, 204), (410, 163)]
Tombstone_Button_Adventure_transform_x = 0
Tombstone_Button_Adventure_transform_y = 0

Tombstone_Button_Adventure_1_transform = [(421, 82), (731, 109), (715, 195), (412, 153)]

Tombstone_Button_Mini_Game_transform = [(411, 178), (715, 226), (693, 305), (412, 251)]
Tombstone_Button_Mini_Game_transform_x = 0
Tombstone_Button_Mini_Game_transform_y = 0

Mini_Game_Back_Button_transfrom = [(18, 568), (129, 568), (129, 594), (18, 594)]
mini_game_btn_offset = 0

Tombstone_Button_puzzle_transform = [(418, 262), (690, 310), (675, 376), (415, 317)]
Tombstone_Button_puzzle_transform_x = 0
Tombstone_Button_puzzle_transform_y = 0

Tombstone_Button_survival_transform = [(417, 327), (674, 384), (660, 445), (423, 385)]
Tombstone_Button_survival_transform_x = 0
Tombstone_Button_survival_transform_y = 0

Create_User_Button_Left_transform = [(180, 375), (380, 375), (380, 415), (180,415)]
Create_User_Button_Left_transform_x = 0
Create_User_Button_Left_transform_y = 0

Create_User_Button_Right_transform = [(402, 375), (605, 375), (605, 415), (402, 415)]
Create_User_Button_Right_transform_x = 0
Create_User_Button_Right_transform_y = 0

Prompt_Create_Button_transform = [(200, 375), (585, 375), (585, 415), (200,415)]
Prompt_Create_Button_transform_x = 0
Prompt_Create_Button_transform_y = 0

Flower_Button_Options_transform = [(573, 482), (637, 488), (638, 520), (562, 510)]
Flower_Button_Help_transform = [(651, 504), (693, 509), (700, 541), (642, 541)]
Flower_Button_Quit_transform = [(712, 506), (765, 507), (771, 538), (710, 532)]

Chenge_User_Button_Transfrom = [(25, 140), (300, 130), (300, 165), (40, 170)]

Win_Button_x = 156
Win_Button_Transfrom_x = (window_width - Win_Button_x) // 2
Win_Button_Transfrom = [(322, 500), (478, 500), (478, 542), (322, 542)]
Win_Button_Transfrom_y = 0

Win_Back_Mune_Button_Transfrom = [(677, 15), (788, 15), (788, 41), (677, 41)]
Win_Back_Mune_Button_x = 0

Chenge_User_Rename = [(134, 433), (381, 433), (381, 471), (134, 471)]
Chenge_User_Rename_y = 0

Chenge_User_Delete = [(403, 433), (648, 433), (648, 471), (403, 471)]
Chenge_User_Delete_y = 0

Chenge_User_Ok = [(133, 480), (380, 480), (380, 518), (133, 518)]
Chenge_User_Ok_y = 0

Chenge_User_Cancel = [(404, 480), (649, 480), (649, 518), (404, 518)]
Chenge_User_Ok_y = 0

Window_Background_x = 0
Grass_Background_x = 0
Window_Stop_one = 0
Window_Stop_two = 0
Window_Stop_Time = 59
Grass_Background_x_Speed = 3
Window_Background_x_Speed = 1.1

Play_font_x = 300
Play_font_y = 133
Play_font_transfrom_x = (window_width - Play_font_x) // 2
Play_font_transfrom_y = (window_height - Play_font_y) // 2
font_size = 0.8

plant_set_h = 0

player_plants = []

Grass_One_Button = []

grass_slots = []

plants = []

set_plant = False

selected_plant = None

Plant_Sound = True

level_sun = 0

cost = 0

sun_cost = 0


card_slots = []

