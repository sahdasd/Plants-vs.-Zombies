import pygame

import json

import random
#4-5水壶
# ------- 先初始化 pygame 和显示窗口 -------
pygame.init()
pygame.mixer.init()
#4-6解锁
# 必须创建一个窗口（哪怕临时），否则 convert_alpha() 无法工作
# 这里用你最终的窗口尺寸，或先用一个临时窗口
# 只是取数字，不会触发图片加载
from Dome.PublicVariable import window_width, window_height
window = pygame.display.set_mode((window_width, window_height))

# 导入显示相关的函数和变量
from Dome.Images import *

# 导入音乐相关的函数和变量
from Dome.Music import *

from Level.level import *

from Dome.ZombieAnimation import *

from Dome.PlantAnimation import *

import Dome.PublicVariable as pv

from Dome.DwarvenFont import *

from Dome.BrianneTod32Font import *

from Dome.BrianneTod16Font import *

from Dome.DwarvenGreenInsetFont import *

from Dome.DwarvenTodcraft15 import *

# 初始化pygame的所有模块（必须调用，否则许多功能无法使用）
# pygame.init()

# 单独初始化pygame的混音器模块（用于声音播放）
# pygame.mixer.init()

# 创建一个Clock对象，用于控制游戏循环的帧率
clock = pygame.time.Clock()

# 存储用户输入的文字
input_text = ""

# 输入框是否处于激活状态（可设为全局）
active = True 

# 开启按键重复：按住不放会连续触发 KEYDOWN 事件（延迟500ms，间隔50ms）
pygame.key.set_repeat(500, 50)

# 播放游戏音乐
Game_music()

# 创建字体实例（只需一次）
dwarf_font = DwarvenFont()

font_brianneTod32 = BrianneTod32Font()

font_brianneTod16 = BrianneTod16Font()

font_green18 = DwarvenGreenInsetFont()

font_brianneTod15 = DwarvenTodcraft15Font()

# 加载图标图片（推荐 .png 或 .ico 格式）
icon_image = pygame.image.load("images/Logo/LogoFlower.png").convert_alpha()

# 设置窗口图标
pygame.display.set_icon(icon_image)

Big_Hand = load_frames(1,25,"images/Zombie/BigHand/")

while True:
    # 更新全局时钟
    pv.clock_time += 1

    Cloud_angle = (Cloud_angle + Cloud_speed) % 360
    rad = math.radians(Cloud_angle)
    x = Cloud_center_x + Cloud_radius * math.sin(rad)
    y = Cloud_center_y + Cloud_radius * math.cos(rad)
    rotated_image = pygame.transform.rotate(cloud_one, (Cloud_angle - 220))
    Cld_one = rotated_image.get_rect(center=(x, y))

    if Cloud_angle >= 230:
        Cloud_angle= 180

    pv.Random_number = random.randint(1, 10)

    #print(scene)
    # 获取当前鼠标位置，返回一个包含x和y坐标的元组
    mouse_x, mouse_y = pygame.mouse.get_pos()

    #print(mouse_x, mouse_y)

    # 控制游戏循环的帧率（这里设置为60帧每秒）
    clock.tick(60)

    # 设置窗口标题为"植物大战僵尸"
    pygame.display.set_caption("Plants vs. Zombies")

    if scene == "Logo":
        # 调整Logo_DopCop图像的亮度
        Logo_DopCop_Brightness += Logo_Brightness_Chenge_Speed
        if Logo_DopCop_Brightness >= 0:
            Logo_DopCop_Brightness = 0
            Logo_Brightness_Chenge_Speed = -5
        elif Logo_DopCop_Brightness == -255:
            Logo_Brightness_Chenge_Speed = 5
            # 场景切换到"Loading"，表示Logo显示完成，进入加载界面
            scene = "Loading"
        # 将调整亮度后的Logo_DopCop图像绘制到窗口上，位置由Logo_DopCop_x和Logo_DopCop_y决定
        chenge_logo = set_brightness(logo_dopcop, Logo_DopCop_Brightness)   
        window.blit(chenge_logo, (Logo_DopCop_x, Logo_DopCop_y))

    elif scene == "Loading":
        if Loading_Background_Logo_y <= 100:
            Loading_Background_Logo_y += Loading_Background_Logo_Move_Speed
        # 将加载背景图像绘制到窗口上，位置为(0, 0)，即窗口的左上角
        window.blit(loading_background, (0, 0))
        window.blit(loading_background_logo, (Loading_Background_Logo_x, Loading_Background_Logo_y - 100))
        window.blit(loading_dirt, (Loading_Dirt_x, 655 - Loading_Background_Logo_y))
        mx, my = pygame.mouse.get_pos()
        Button_one = point_in_convex_polygon(mx, my, Loading_Button_transform)
        Color = (255, 255, 0)
        if Button_one:
            Color = (255, 0, 0)
        if Loading_Grass_Home < Loading_Grass_Width:
            Loading_Grass_Home += Loading_Grass_Move_Speed
            Text_Loading = font_brianneTod16.render("LOADING...",color=Color)
            window.blit(Text_Loading, (350, 665 - Loading_Background_Logo_y))
        else:
            # 场景切换到"Loading_Done"，表示加载完成，进入加载完成界面
            Text_Start_One = font_brianneTod16.render("CLICK",color=Color)
            Text_Start_Two = font_brianneTod16.render("TO",color=Color)
            Text_Start_Three = font_brianneTod16.render("START!",color=Color)
            window.blit(Text_Start_One, (315, 665 - Loading_Background_Logo_y))
            window.blit(Text_Start_Two, (375, 665 - Loading_Background_Logo_y))
            window.blit(Text_Start_Three, (405, 665 - Loading_Background_Logo_y))
            scene = "Loading_Dome"

        window.blit(loading_grass, (Loading_Grass_x - 2,  635 - Loading_Background_Logo_y), area = pygame.Rect(0, 0, Loading_Grass_Home, 35))
        Loading_Cap_Angle -= Loading_Cap_Angle_Speed
        #旋转
        if Loading_Cap_Angle == 360:
            Loading_Cap_Angle = 360
        #缩放
        if Loading_Cap_Proportion <= 1 and Loading_Cap_Proportion > 0.3:
            Loading_Cap_Proportion -= Loading_Cap_Proportion_Speed
            Loading_Cap_Move_Speed += 0.0006
            if Loading_Cap_Height <= 73 and Loading_Cap_Height > 0:
                Loading_Cap_Height -= 0.07
        rotated3 = pygame.transform.rotozoom(loading_cop, Loading_Cap_Angle, Loading_Cap_Proportion)
        cx = Loading_Cap_x
        cy = 705 - Loading_Background_Logo_y - Loading_Cap_Height
        rect = rotated3.get_rect(center=(cx, cy))
        if Loading_Cap_x < 550:
            Loading_Cap_x += Loading_Cap_Move_Speed
            window.blit(rotated3, rect.topleft)

    if scene == "Loading_Dome":
        mx, my = pygame.mouse.get_pos()
        Button_one = point_in_convex_polygon(mx, my, Loading_Button_transform)
        Color = (255, 255, 0)
        if Button_one:
            Color = (255, 0, 0)
        Text_Start_One = font_brianneTod16.render("CLICK",color=Color)
        Text_Start_Two = font_brianneTod16.render("TO",color=Color)
        Text_Start_Three = font_brianneTod16.render("START!",color=Color)
        window.blit(Text_Start_One, (315, 545))
        window.blit(Text_Start_Two, (375, 545))
        window.blit(Text_Start_Three, (405, 545))

    if scene == "Mune":
        if mune_music == True:
            Game_music()
            mune_music = False
        if 0 < Mune_Updown_Height <= 200:
            Mune_Updown_Height -= Mune_Updown_Speed
        if 0 < Mune_Tombstone_Updawn_Height <= 1200:
            Mune_Tombstone_Updawn_Height -= Mune_Tombstone_Updawn_Speed
        #切换倒计时
        if 0 <= Mune_Chenge_Time <= 1200:
            Mune_Chenge_Time -= Mune_Tombstone_Updawn_Speed
        #背景图片
        window.blit(mune_background, (0, 0))
        window.blit(rotated_image, Cld_one.topleft)
        window.blit(mune_house, (80, 250 + Mune_Updown_Height))
        window.blit(mune_tree, (0, -80 + Mune_Updown_Height))
        window.blit(mune_tombstone, (70, 40 + Mune_Tombstone_Updawn_Height))

        mx, my = pygame.mouse.get_pos()
        Button_one = point_in_convex_polygon(mx, my, Flower_Button_Options_transform)
        if Button_one:
            window.blit(flower_button_potions_brightness, (565, 490))
        else:
            window.blit(flower_button_potions, (565, 490 + Mune_Tombstone_Updawn_Height))

        Button_one = point_in_convex_polygon(mx, my, Flower_Button_Help_transform)
        if Button_one:
            window.blit(flower_button_help_brightness, (645, 525))
        else:
            window.blit(flower_button_help, (645, 525 + Mune_Tombstone_Updawn_Height))
            
        Button_one = point_in_convex_polygon(mx, my, Flower_Button_Quit_transform)
        if Button_one:
            window.blit(flower_button_quit_brightness, (720, 513))
        else:
            window.blit(flower_button_quit, (720, 513 + Mune_Tombstone_Updawn_Height))

        if level == 0:
            # 绘制墓碑按钮一的亮度图像
            window.blit(tombstone_button_adventure_brightness, (398, 67 + Mune_Tombstone_Updawn_Height))
            mx, my = pygame.mouse.get_pos()
            Button_one = point_in_convex_polygon(mx, my, Tombstone_Button_Adventure_transform)
            if Button_one:
                window.blit(tombstone_button_adventure_ray, (405 + Tombstone_Button_Adventure_transform_x, 65 + Tombstone_Button_Adventure_transform_y + Mune_Tombstone_Updawn_Height))
            else:
                window.blit(tombstone_button_adventure, (405, 65 + Mune_Tombstone_Updawn_Height))
                Tombstone_Button_Adventure_transform_x = 0
                Tombstone_Button_Adventure_transform_y = 0
        else:
            window.blit(tombstone_button_adventure_1_brightness, (405, 80 + Mune_Tombstone_Updawn_Height))
            mx, my = pygame.mouse.get_pos()
            Button_one = point_in_convex_polygon(mx, my, Tombstone_Button_Adventure_1_transform)
            if Button_one:
                window.blit(tombstone_button_adventure_1_ray, (405 + Tombstone_Button_Adventure_transform_x, 80 + Tombstone_Button_Adventure_transform_x + Mune_Tombstone_Updawn_Height))
            else:
                window.blit(tombstone_button_adventure_1, (405, 80 + Mune_Tombstone_Updawn_Height))
                Tombstone_Button_Adventure_transform_x = 0
                Tombstone_Button_Adventure_transform_y = 0
            if level > 0:
                serial_number = (level + 10) // 10
                level_number = (level % 10) + 1
                Serial_Number = font_brianneTod15.render(str(serial_number))
                italic_Serial_Number = italicize(Serial_Number, angle=10)
                Level_Number = font_brianneTod15.render(str(level_number))
                italic_Level_Number = italicize(Level_Number, angle=10)
                window.blit(italic_Serial_Number, (558 + Tombstone_Button_Adventure_transform_x , 165 + Mune_Tombstone_Updawn_Height + Tombstone_Button_Adventure_transform_x))
                window.blit(italic_Level_Number, (575 + Tombstone_Button_Adventure_transform_x , 168 + Mune_Tombstone_Updawn_Height + Tombstone_Button_Adventure_transform_x))
        
        # 绘制墓碑按钮二的亮度图像
        window.blit(tombstone_button_mini_game_brightness, (405, 178 + Mune_Tombstone_Updawn_Height))
        mx, my = pygame.mouse.get_pos()
        Button_one = point_in_convex_polygon(mx, my, Tombstone_Button_Mini_Game_transform)
        if Button_one:
            if level >= 21:
                window.blit(tombstone_button_mini_game_ray, (405 + Tombstone_Button_Mini_Game_transform_x, 172 + Tombstone_Button_Mini_Game_transform_y + Mune_Tombstone_Updawn_Height))
            else:
                window.blit(tombstone_button_mini_game, (405 + Tombstone_Button_Mini_Game_transform_x, 172 + Tombstone_Button_Mini_Game_transform_y + Mune_Tombstone_Updawn_Height))
                window.blit(tombstone_button_mini_game_brightness_chenge, (405 + Tombstone_Button_Mini_Game_transform_x, 172 + Tombstone_Button_Mini_Game_transform_y + Mune_Tombstone_Updawn_Height))
                window.blit(tombstone_button_mini_game_brightness_chenge, (405 + Tombstone_Button_Mini_Game_transform_x, 172 + Tombstone_Button_Mini_Game_transform_y + Mune_Tombstone_Updawn_Height))
        else:
            if level >= 21:
                window.blit(tombstone_button_mini_game, (405, 172 + Mune_Tombstone_Updawn_Height))
            else:
                window.blit(tombstone_button_mini_game, (405, 172 + Mune_Tombstone_Updawn_Height))
                window.blit(tombstone_button_mini_game_brightness_chenge, (405, 172 + Mune_Tombstone_Updawn_Height))
                window.blit(tombstone_button_mini_game_brightness_chenge, (405, 172 + Mune_Tombstone_Updawn_Height))

        window.blit(tombstone_button_puzzle_brightness, (413, 258 + Mune_Tombstone_Updawn_Height))
        mx, my = pygame.mouse.get_pos()
        Button_one = point_in_convex_polygon(mx, my, Tombstone_Button_puzzle_transform)
        if Button_one:
            if level >= 32:
                window.blit(tombstone_button_puzzle_ray, (410 + Tombstone_Button_puzzle_transform_x, 259 + Tombstone_Button_puzzle_transform_y + Mune_Tombstone_Updawn_Height))
            else:
                window.blit(tombstone_button_puzzle, (410 + Tombstone_Button_puzzle_transform_x, 259 + Tombstone_Button_puzzle_transform_y + Mune_Tombstone_Updawn_Height))
                window.blit(tombstone_button_puzzle_brightness_chenge, (410 + Tombstone_Button_puzzle_transform_x, 259 + Tombstone_Button_puzzle_transform_y + Mune_Tombstone_Updawn_Height))
                window.blit(tombstone_button_puzzle_brightness_chenge, (410 + Tombstone_Button_puzzle_transform_x, 259 + Tombstone_Button_puzzle_transform_y + Mune_Tombstone_Updawn_Height))
        else:
            if level >= 32:
                window.blit(tombstone_button_puzzle, (410, 259 + Mune_Tombstone_Updawn_Height))
            else:
                window.blit(tombstone_button_puzzle, (410, 259 + Mune_Tombstone_Updawn_Height))
                window.blit(tombstone_button_puzzle_brightness_chenge, (410, 259 + Mune_Tombstone_Updawn_Height))
                window.blit(tombstone_button_puzzle_brightness_chenge, (410, 259 + Mune_Tombstone_Updawn_Height))
        

        window.blit(tombstone_button_survival_brightness, (413, 330 + Mune_Tombstone_Updawn_Height))
        mx, my = pygame.mouse.get_pos()
        Button_one = point_in_convex_polygon(mx, my, Tombstone_Button_survival_transform)
        if Button_one:
            if level >= 32:
                window.blit(tombstone_button_survival_ray, (410 + Tombstone_Button_survival_transform_x, 325 + Tombstone_Button_survival_transform_y + Mune_Tombstone_Updawn_Height))
            else:
                window.blit(tombstone_button_survival, (410 + Tombstone_Button_survival_transform_x, 325 + Tombstone_Button_survival_transform_y + Mune_Tombstone_Updawn_Height))
                window.blit(tombstone_button_survival_brightness_chenge, (410 + Tombstone_Button_survival_transform_x, 325 + Tombstone_Button_survival_transform_y + Mune_Tombstone_Updawn_Height))
                window.blit(tombstone_button_survival_brightness_chenge, (410 + Tombstone_Button_survival_transform_x, 325 + Tombstone_Button_survival_transform_y + Mune_Tombstone_Updawn_Height))

        else:
            if level >= 32:
                window.blit(tombstone_button_survival, (410, 325 + Mune_Tombstone_Updawn_Height))
            else:
                window.blit(tombstone_button_survival, (410, 325 + Mune_Tombstone_Updawn_Height))
                window.blit(tombstone_button_survival_brightness_chenge, (410, 325 + Mune_Tombstone_Updawn_Height))
                window.blit(tombstone_button_survival_brightness_chenge, (410, 325 + Mune_Tombstone_Updawn_Height))

        load_uid_number()
        if name != None:
            if -200 <= Wood_Height_y < 0:
                Wood_Height_y += 10
            elif 0 <= Wood_Height_y_one < 100:
                Wood_Height_y_one += 10
            elif 0 <= Wood_Height_y_two < 50:
                Wood_Height_y_two += 5
            window.blit(wood, (20, 39 + Wood_Height_y + Wood_Height_y_one + Wood_Height_y_two - 8))
            mx, my = pygame.mouse.get_pos()
            Button_one = point_in_convex_polygon(mx, my, Chenge_User_Button_Transfrom)
            window.blit(user_name_chenge_button, (20, 35 + Wood_Height_y + Wood_Height_y_one - 8))
            window.blit(user_name, (20, Wood_Height_y - 8))
            if Wood_Height_y_one == 100:
                window.blit(user_name_chenge_button, (20, 135 - 8))
                if Button_one:
                    window.blit(user_name_chenge_button_ray, (20, 135 - 8))
            if Wood_Height_y_two == 50:
                window.blit(wood, (20, 189 - 8))
            font_name = font_brianneTod16.render(name + "!")
            width = font_name.get_width()
            x = (343 - width) // 2
            window.blit(font_name,(x, 91 + Wood_Height_y - 8))
        elif Mune_Chenge_Time == -30:
            scene = "Create_User_Name"

    if scene == "Create_User_Name":
        #背景图片
        window.blit(mune_background, (0, 0))
        window.blit(mune_house, (80, 250))
        window.blit(mune_tree, (0, -80))
        window.blit(mune_tombstone, (70, 40))

        window.blit(tombstone_button_adventure_brightness, (398, 67))
        window.blit(tombstone_button_adventure, (405, 65))
        
        # 绘制墓碑按钮二的亮度图像
        window.blit(tombstone_button_mini_game_brightness, (405, 178))
        window.blit(tombstone_button_mini_game, (405, 172))
        window.blit(tombstone_button_mini_game_brightness_chenge, (405, 172))
        window.blit(tombstone_button_mini_game_brightness_chenge, (405, 172))

        window.blit(tombstone_button_puzzle_brightness, (413, 258))
        window.blit(tombstone_button_puzzle, (410, 259))
        window.blit(tombstone_button_puzzle_brightness_chenge, (410, 259))
        window.blit(tombstone_button_puzzle_brightness_chenge, (410, 259))
        

        window.blit(tombstone_button_survival_brightness, (413, 330))
        window.blit(tombstone_button_survival, (410, 325))
        window.blit(tombstone_button_survival_brightness_chenge, (410, 325))
        window.blit(tombstone_button_survival_brightness_chenge, (410, 325))

        window.blit(flower_button_potions, (565, 490))
        window.blit(flower_button_quit, (720, 513))
        window.blit(flower_button_help, (645, 525))


        window.blit(create_user_two_right, (534, 190))
        window.blit(create_user_two, (441, 190))
        window.blit(create_user_two, (348, 190))
        window.blit(create_user_two, (255, 190))
        window.blit(create_user_two_left, (148, 190))
        window.blit(create_user_three_left, (148, 285))
        window.blit(create_user_three, (255, 285))
        window.blit(create_user_three, (348, 285))
        window.blit(create_user_three, (441, 285))
        window.blit(create_user_three_right, (534, 285))
        window.blit(create_user_four_left, (148, 342))
        window.blit(create_user_four, (255, 342))
        window.blit(create_user_four, (348, 342))
        window.blit(create_user_four, (441, 342))
        window.blit(create_user_four_right, (534, 342))
        window.blit(create_user_one, (306.5, 145))

        window.blit(prompt_font, (273, 225))

        Text_OK = font_green18.render("OK")
        Text_Cancel = font_green18.render("CANCEL")

        mx, my = pygame.mouse.get_pos()
        Button_one = point_in_convex_polygon(mx, my, Create_User_Button_Left_transform)
        if Button_one:
            window.blit(button_left, (178 + Create_User_Button_Left_transform_x, 374 + Create_User_Button_Left_transform_y))
            window.blit(button, (214 + Create_User_Button_Left_transform_x, 374 + Create_User_Button_Left_transform_y))
            window.blit(button, (260 + Create_User_Button_Left_transform_x, 374 + Create_User_Button_Left_transform_y))
            window.blit(button, (306 + Create_User_Button_Left_transform_x, 374 + Create_User_Button_Left_transform_y))
            window.blit(button_right, (352 + Create_User_Button_Left_transform_x, 374 + Create_User_Button_Left_transform_y))
            window.blit(Text_OK, (263 + Create_User_Button_Left_transform_x, 380 + Create_User_Button_Left_transform_y))
        else:
            window.blit(button_left, (178, 374))
            window.blit(button, (214, 374))
            window.blit(button, (260, 374))
            window.blit(button, (306, 374))
            window.blit(button_right, (352, 374))
            window.blit(Text_OK, (263, 380))
        

        mx, my = pygame.mouse.get_pos()
        Button_one = point_in_convex_polygon(mx, my, Create_User_Button_Right_transform)
        if Button_one:
            window.blit(button_left, (401 + Create_User_Button_Right_transform_x, 374 + Create_User_Button_Right_transform_y))
            window.blit(button, (437 + Create_User_Button_Right_transform_x, 374 + Create_User_Button_Right_transform_y))
            window.blit(button, (483 + Create_User_Button_Right_transform_x, 374 + Create_User_Button_Right_transform_y))
            window.blit(button, (529 + Create_User_Button_Right_transform_x, 374 + Create_User_Button_Right_transform_y))
            window.blit(button_right, (575 + Create_User_Button_Right_transform_x, 374 + Create_User_Button_Right_transform_y))
            window.blit(Text_Cancel, (460 + Create_User_Button_Right_transform_x, 380 + Create_User_Button_Right_transform_y))
        else:
            window.blit(button_left, (401, 374))
            window.blit(button, (437, 374))
            window.blit(button, (483, 374))
            window.blit(button, (529, 374))
            window.blit(button_right, (575, 374))
            window.blit(Text_Cancel, (460, 380))

        draw_nine_patch(window, input_name, pygame.Rect(187, 295, 415, 35), (10, 10, 10, 10))
        User_Input = font_brianneTod16.render(input_text)
        width = User_Input.get_width()
        Ray = font_brianneTod16.render("I")
        Ray_x = 30
        Ray_x -= 1
        if Ray_x <= 30:
            window.blit(Ray, (195 + width, 300))
        else:
            Ray_x = 30
            draw_nine_patch(window, input_name, pygame.Rect(187, 295, 415, 35), (10, 10, 10, 10))
        window.blit(User_Input, (195, 300))

    if scene == "Chenge_User":
        #背景图片
        window.blit(mune_background, (0, 0))
        window.blit(mune_house, (80, 250))
        window.blit(rotated_image, Cld_one.topleft)
        window.blit(mune_tree, (0, -80))
        window.blit(mune_tombstone, (70, 40))

        window.blit(user_name, (20, Wood_Height_y - 8))
        window.blit(user_name_chenge_button, (20, 35 + Wood_Height_y + Wood_Height_y_one - 8))
        window.blit(wood, (20, 39 + Wood_Height_y + Wood_Height_y_one + Wood_Height_y_two - 8))
        font_name = font_brianneTod16.render(name + "!")
        x = (343 - width) // 2
        window.blit(font_name,(x, 91 + Wood_Height_y - 8))

        window.blit(tombstone_button_adventure_brightness, (398, 67))
        window.blit(tombstone_button_adventure, (405, 65))
        
        # 绘制墓碑按钮二的亮度图像
        window.blit(tombstone_button_mini_game_brightness, (405, 178))
        window.blit(tombstone_button_mini_game, (405, 172))
        window.blit(tombstone_button_mini_game_brightness_chenge, (405, 172))
        window.blit(tombstone_button_mini_game_brightness_chenge, (405, 172))

        window.blit(tombstone_button_puzzle_brightness, (413, 258))
        window.blit(tombstone_button_puzzle, (410, 259))
        window.blit(tombstone_button_puzzle_brightness_chenge, (410, 259))
        window.blit(tombstone_button_puzzle_brightness_chenge, (410, 259))
        

        window.blit(tombstone_button_survival_brightness, (413, 330))
        window.blit(tombstone_button_survival, (410, 325))
        window.blit(tombstone_button_survival_brightness_chenge, (410, 325))
        window.blit(tombstone_button_survival_brightness_chenge, (410, 325))

        window.blit(flower_button_potions, (565, 490))
        window.blit(flower_button_quit, (720, 513))
        window.blit(flower_button_help, (645, 525))

        window.blit(create_user_two_right, (579, 92))
        window.blit(create_user_two, (486, 92))
        window.blit(create_user_two, (393, 92))
        window.blit(create_user_two, (300, 92))
        window.blit(create_user_two, (207, 92))
        window.blit(create_user_two_left, (100, 92))
        window.blit(create_user_three_left, (100, 187))
        window.blit(create_user_three, (207, 187))
        window.blit(create_user_three, (300, 187))
        window.blit(create_user_three, (393, 187))
        window.blit(create_user_three, (486, 187))
        window.blit(create_user_three_right, (579, 187))

        window.blit(create_user_three_left, (100, 244))
        window.blit(create_user_three, (207, 244))
        window.blit(create_user_three, (300, 244))
        window.blit(create_user_three, (393, 244))
        window.blit(create_user_three, (486, 244))
        window.blit(create_user_three_right, (579, 244))
        window.blit(create_user_three_left, (100, 301))
        window.blit(create_user_three, (207, 301))
        window.blit(create_user_three, (300, 301))
        window.blit(create_user_three, (393, 301))
        window.blit(create_user_three, (486, 301))
        window.blit(create_user_three_right, (579, 301))

        window.blit(create_user_three_left, (100, 348))
        window.blit(create_user_three, (207, 348))
        window.blit(create_user_three, (300, 348))
        window.blit(create_user_three, (393, 348))
        window.blit(create_user_three, (486, 348))
        window.blit(create_user_three_right, (579, 348))
        window.blit(create_user_five_left, (100, 405))
        window.blit(create_user_five, (207, 405))
        window.blit(create_user_five, (300, 405))
        window.blit(create_user_five, (393, 405))
        window.blit(create_user_five, (486, 405))
        window.blit(create_user_five_right, (579, 405))
        window.blit(create_user_one, (306.5, 47))

        Text_OK = font_green18.render("OK")
        Text_Cancel = font_green18.render("CANCEL")
        Text_Rename = font_green18.render("RENAME")
        Text_Delete = font_green18.render("DELETE")
        
        mx, my = pygame.mouse.get_pos()
        Button_one = point_in_convex_polygon(mx, my, Chenge_User_Rename)
        if Button_one:
            window.blit(button_left, (132 + Chenge_User_Rename_y, 432 + Chenge_User_Rename_y))
            window.blit(button, (168 + Chenge_User_Rename_y, 432 + Chenge_User_Rename_y))
            window.blit(button, (214 + Chenge_User_Rename_y, 432 + Chenge_User_Rename_y))
            window.blit(button, (260 + Chenge_User_Rename_y, 432 + Chenge_User_Rename_y))
            window.blit(button, (306 + Chenge_User_Rename_y, 432 + Chenge_User_Rename_y))
            window.blit(button_right, (352 + Chenge_User_Rename_y, 432 + Chenge_User_Rename_y))
            window.blit(Text_Rename, (215 + Chenge_User_Rename_y, 438 + Chenge_User_Rename_y))
        else:
            window.blit(button_left, (132, 432))
            window.blit(button, (168, 432))
            window.blit(button, (214, 432))
            window.blit(button, (260, 432))
            window.blit(button, (306, 432))
            window.blit(button_right, (352, 432))
            window.blit(Text_Rename, (215, 438))
            Chenge_User_Rename_y = 0

        Button_one = point_in_convex_polygon(mx, my, Chenge_User_Delete)
        if Button_one:
            window.blit(button_left, (401 + Chenge_User_Delete_y, 432 + Chenge_User_Delete_y))
            window.blit(button, (437 + Chenge_User_Delete_y, 432 + Chenge_User_Delete_y))
            window.blit(button, (483 + Chenge_User_Delete_y, 432 + Chenge_User_Delete_y))
            window.blit(button, (529 + Chenge_User_Delete_y, 432 + Chenge_User_Delete_y))
            window.blit(button, (575 + Chenge_User_Delete_y, 432 + Chenge_User_Delete_y))
            window.blit(button_right, (621 + Chenge_User_Delete_y, 432 + Chenge_User_Delete_y))
            window.blit(Text_Delete, (485 + Chenge_User_Delete_y, 438 + Chenge_User_Delete_y))
        else:
            window.blit(button_left, (401, 432))
            window.blit(button, (437, 432))
            window.blit(button, (483, 432))
            window.blit(button, (529, 432))
            window.blit(button, (575, 432))
            window.blit(button_right, (621, 432))
            window.blit(Text_Delete, (485, 438))
            Chenge_User_Delete_y = 0

        Button_one = point_in_convex_polygon(mx, my, Chenge_User_Ok)
        if Button_one:
            window.blit(button_left, (132 + Chenge_User_Ok_y, 478 + Chenge_User_Ok_y))
            window.blit(button, (168 + Chenge_User_Ok_y, 478 + Chenge_User_Ok_y))
            window.blit(button, (214 + Chenge_User_Ok_y, 478 + Chenge_User_Ok_y))
            window.blit(button, (260 + Chenge_User_Ok_y, 478 + Chenge_User_Ok_y))
            window.blit(button, (306 + Chenge_User_Ok_y, 478 + Chenge_User_Ok_y))
            window.blit(button_right, (352 + Chenge_User_Ok_y, 478 + Chenge_User_Ok_y))
            window.blit(Text_OK, (245 + Chenge_User_Ok_y, 484 + Chenge_User_Ok_y))
        else:
            window.blit(button_left, (132, 478))
            window.blit(button, (168, 478))
            window.blit(button, (214, 478))
            window.blit(button, (260, 478))
            window.blit(button, (306, 478))
            window.blit(button_right, (352, 478))
            window.blit(Text_OK, (245, 484))
            Chenge_User_Ok_y = 0

        Button_one = point_in_convex_polygon(mx, my, Chenge_User_Cancel)
        if Button_one:
            window.blit(button_left, (401 + Chenge_User_Cancel_y, 478 + Chenge_User_Cancel_y))
            window.blit(button, (437 + Chenge_User_Cancel_y, 478 + Chenge_User_Cancel_y))
            window.blit(button, (483 + Chenge_User_Cancel_y, 478 + Chenge_User_Cancel_y))
            window.blit(button, (529 + Chenge_User_Cancel_y, 478 + Chenge_User_Cancel_y))
            window.blit(button, (575 + Chenge_User_Cancel_y, 478 + Chenge_User_Cancel_y))
            window.blit(button_right, (621 + Chenge_User_Cancel_y, 478 + Chenge_User_Cancel_y))
            window.blit(Text_Cancel, (485 + Chenge_User_Cancel_y, 484 + Chenge_User_Cancel_y))
        else:
            window.blit(button_left, (401, 478))
            window.blit(button, (437, 478))
            window.blit(button, (483, 478))
            window.blit(button, (529, 478))
            window.blit(button, (575, 478))
            window.blit(button_right, (621, 478))
            window.blit(Text_Cancel, (485, 484))
            Chenge_User_Cancel_y = 0


    if scene == "Prompt_Create":
        #背景图片
        window.blit(mune_background, (0, 0))
        window.blit(mune_house, (80, 250))
        window.blit(mune_tree, (0, -80))
        window.blit(mune_tombstone, (70, 40))
        window.blit(tombstone_button_adventure_brightness, (398, 67))
        window.blit(tombstone_button_adventure, (405, 65))

        window.blit(flower_button_potions, (565, 490))
        window.blit(flower_button_quit, (720, 513))
        window.blit(flower_button_help, (645, 525))
        
        # 绘制墓碑按钮二的亮度图像
        window.blit(tombstone_button_mini_game_brightness, (405, 178))
        window.blit(tombstone_button_mini_game, (405, 172))
        window.blit(tombstone_button_mini_game_brightness_chenge, (405, 172))
        window.blit(tombstone_button_mini_game_brightness_chenge, (405, 172))

        window.blit(tombstone_button_puzzle_brightness, (413, 258))
        window.blit(tombstone_button_puzzle, (410, 259))
        window.blit(tombstone_button_puzzle_brightness_chenge, (410, 259))
        window.blit(tombstone_button_puzzle_brightness_chenge, (410, 259))

        window.blit(tombstone_button_survival_brightness, (413, 330))
        window.blit(tombstone_button_survival, (410, 325))
        window.blit(tombstone_button_survival_brightness_chenge, (410, 325))
        window.blit(tombstone_button_survival_brightness_chenge, (410, 325))

        window.blit(create_user_two_right, (534, 190))
        window.blit(create_user_two, (441, 190))
        window.blit(create_user_two, (348, 190))
        window.blit(create_user_two, (255, 190))
        window.blit(create_user_two_left, (148, 190))
        window.blit(create_user_three_left, (148, 285))
        window.blit(create_user_three, (255, 285))
        window.blit(create_user_three, (348, 285))
        window.blit(create_user_three, (441, 285))
        window.blit(create_user_three_right, (534, 285))
        window.blit(create_user_four_left, (148, 342))
        window.blit(create_user_four, (255, 342))
        window.blit(create_user_four, (348, 342))
        window.blit(create_user_four, (441, 342))
        window.blit(create_user_four_right, (534, 342))
        window.blit(create_user_one, (306.5, 145))

        Text_OK = font_green18.render("OK")
        mx, my = pygame.mouse.get_pos()
        Button_one = point_in_convex_polygon(mx, my, Prompt_Create_Button_transform)
        if Button_one:
            window.blit(button_left, (198 + Prompt_Create_Button_transform_x, 374 + Prompt_Create_Button_transform_y))
            window.blit(button, (234 + Prompt_Create_Button_transform_x, 374 + Prompt_Create_Button_transform_y))
            window.blit(button, (280 + Prompt_Create_Button_transform_x, 374 + Prompt_Create_Button_transform_y))
            window.blit(button, (326 + Prompt_Create_Button_transform_x, 374 + Prompt_Create_Button_transform_y))
            window.blit(button, (372 + Prompt_Create_Button_transform_x, 374 + Prompt_Create_Button_transform_y))
            window.blit(button, (418 + Prompt_Create_Button_transform_x, 374 + Prompt_Create_Button_transform_y))
            window.blit(button, (464 + Prompt_Create_Button_transform_x, 374 + Prompt_Create_Button_transform_y))
            window.blit(button, (510 + Prompt_Create_Button_transform_x, 374 + Prompt_Create_Button_transform_y))
            window.blit(button_right, (556 + Prompt_Create_Button_transform_x, 374 + Prompt_Create_Button_transform_y))
            window.blit(Text_OK, (375 + Prompt_Create_Button_transform_x, 380 + Prompt_Create_Button_transform_y))

        else:
            window.blit(button_left, (198, 374))
            window.blit(button, (234, 374))
            window.blit(button, (280, 374))
            window.blit(button, (326, 374))
            window.blit(button, (372, 374))
            window.blit(button, (418, 374))
            window.blit(button, (464, 374))
            window.blit(button, (510, 374))
            window.blit(button_right, (556, 374))
            window.blit(Text_OK, (375, 380))
        window.blit(prompt_font_one, (185, 230))
        
    if scene == "Loading_Game":
        
        #背景图片
        window.blit(mune_background, (0, 0))
        window.blit(rotated_image, Cld_one.topleft)
        window.blit(mune_house, (80, 250))
        window.blit(mune_tree, (0, -80))
        window.blit(mune_tombstone, (70, 40))
        window.blit(user_name, (20, -8))
        font_name = font_brianneTod16.render(name + "!")
        width = font_name.get_width()
        x = (343 - width) // 2
        window.blit(font_name,(x, 83))
        window.blit(user_name_chenge_button, (20, 127))
        window.blit(wood, (20, 181))

        
        if level == 0:
            window.blit(tombstone_button_adventure_brightness, (398, 67))
            window.blit(tombstone_button_adventure_ray, (405, 65))
            window.blit(tombstone_button_adventure, (405, 65))
        else:
            window.blit(tombstone_button_adventure_1_brightness, (405, 80))
            window.blit(tombstone_button_adventure_1_ray, (405, 80))
            window.blit(tombstone_button_adventure_1, (405, 80))
        if level > 1:
            serial_number = (level + 10) // 10
            level_number = (level % 10) + 1
            Serial_Number = font_brianneTod15.render(str(serial_number))
            italic_Serial_Number = italicize(Serial_Number, angle=10)
            Level_Number = font_brianneTod15.render(str(level_number))
            italic_Level_Number = italicize(Level_Number, angle=10)
            window.blit(italic_Serial_Number, (558, 165))
            window.blit(italic_Level_Number, (575, 168))

        # 绘制墓碑按钮二的亮度图像
        window.blit(tombstone_button_mini_game_brightness, (405, 178))
        if level >= 21:
            window.blit(tombstone_button_mini_game, (405, 172))
        else:
            window.blit(tombstone_button_mini_game, (405, 172))
            window.blit(tombstone_button_mini_game_brightness_chenge, (405, 172))
            window.blit(tombstone_button_mini_game_brightness_chenge, (405, 172))

        window.blit(tombstone_button_puzzle_brightness, (413, 258))
        if level >= 32:
            window.blit(tombstone_button_puzzle, (410, 259))
        else:
            window.blit(tombstone_button_puzzle, (410, 259))
            window.blit(tombstone_button_puzzle_brightness_chenge, (410, 259))
            window.blit(tombstone_button_puzzle_brightness_chenge, (410, 259))
        

        window.blit(tombstone_button_survival_brightness, (413, 330))
        if level >= 32:
            window.blit(tombstone_button_survival, (410, 325))
        else:
            window.blit(tombstone_button_survival, (410, 325))
            window.blit(tombstone_button_survival_brightness_chenge, (410, 325))
            window.blit(tombstone_button_survival_brightness_chenge, (410, 325))
        

        window.blit(flower_button_potions, (565, 490))
        window.blit(flower_button_help, (645, 525))
        window.blit(flower_button_quit, (720, 513))

        if pv.clock_time % 2 == 0:
            if pv.frame_hand < 24:
                pv.frame_hand += 1
        window.blit(Big_Hand[pv.frame_hand], (-90, 0))

        if 0 < Music_Time <= 1:
            Music_Time -= 1
            pygame.mixer.music.stop()
            Lose_music.play()
        if 0 < Loading_Mune_Music_Time <= 300:
            Loading_Mune_Music_Time -= 1
            if Loading_Mune_Music_Time <= 220:
                if 0 < evillaugh_Time <= 1:
                    evillaugh_Time -= 1
                    Loading_Mune_music.play()
        else:
            
            scene = "Game"
        

    if scene == "Game":

        

        if level == 11:

            start_level(window)
        else:
            start_level(window)
        

    if scene == "win":
        window.blit(adventure_win, (0, 0))
        window.blit(card,(
            (window_width - 100) // 2 , 130
        ))
        mx, my = pygame.mouse.get_pos()
        Button_one = point_in_convex_polygon(mx, my, Win_Button_Transfrom)
        if Button_one:
            window.blit(adventure_win_button,(Win_Button_Transfrom_x + Win_Button_Transfrom_y, 500 + Win_Button_Transfrom_y))
            window.blit(adventure_win_button_ray,(Win_Button_Transfrom_x + Win_Button_Transfrom_y, 500 + Win_Button_Transfrom_y))
        else:
            window.blit(adventure_win_button,(Win_Button_Transfrom_x, 500))
            Win_Button_Transfrom_y = 0
        
        Button_one = point_in_convex_polygon(mx, my, Win_Back_Mune_Button_Transfrom)
        if Button_one:
            window.blit(button2_ray,(677 + Win_Back_Mune_Button_x, 15 + Win_Back_Mune_Button_x))
        else:
            window.blit(button2,(677, 15))
            Win_Back_Mune_Button_x = 0


    if scene == "Mini_Game_Mune":
        window.blit(challenge_background, (0, 0))
        if Choose_Your_Seeds == True:
            Choose_Plant()
            Choose_Your_Seeds = False
        mx, my = pygame.mouse.get_pos()
        Button_one = point_in_convex_polygon(mx, my, Mini_Game_Back_Button_transfrom)
        if Button_one:
            window.blit(button2_ray, (18 + mini_game_btn_offset, 568 + mini_game_btn_offset))
        else:
            mini_game_btn_offset = 0
            window.blit(button2, (18, 568))

    
    # 更新显示内容
    pygame.display.flip()



    # 处理事件（如键盘输入、鼠标点击等）
    for event in pygame.event.get():
        # 如果用户点击关闭窗口按钮
        if event.type == pygame.QUIT:
            # 退出pygame
            pygame.quit()
            # 退出程序
            exit()
        if scene == "Create_User_Name":
            if event.type == pygame.KEYDOWN and active:
                # 回车确认
                if event.key == pygame.K_RETURN:       
                    print("用户输入:", input_text)
                    # 清空
                    input_text = ""
                # 删除最后一个字符
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                else:
                    # 直接使用 event.unicode 获取可打印字符（支持中文）
                    input_text += event.unicode
        
        
        start_button_rect = pygame.Rect(Loading_Dirt_x, 650 - Loading_Background_Logo_y, Loading_Dirt_Width, 54)
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and scene == "Loading_Dome":
            if start_button_rect.collidepoint(mouse_x, mouse_y):
                scene = "Mune"

        # 鼠标按下
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if scene == "Create_User_Name":
                if point_in_convex_polygon(event.pos[0], event.pos[1], Create_User_Button_Left_transform):
                    Create_User_Button_Left_transform_x = 2
                    Create_User_Button_Left_transform_y = 2
                elif point_in_convex_polygon(event.pos[0], event.pos[1], Create_User_Button_Right_transform):
                    Create_User_Button_Right_transform_x = 2
                    Create_User_Button_Right_transform_y = 2
            elif scene == "Prompt_Create":
                if point_in_convex_polygon(event.pos[0], event.pos[1], Prompt_Create_Button_transform):
                    Prompt_Create_Button_transform_x = 2
                    Prompt_Create_Button_transform_y = 2

        # 鼠标释放
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if scene == "Create_User_Name":
                if point_in_convex_polygon(event.pos[0], event.pos[1], Create_User_Button_Left_transform):
                    Create_User_Button_Left_transform_x = 0
                    Create_User_Button_Left_transform_y = 0
                    if input_text.strip() == "":
                        scene = "Prompt_Create"
                    else:
                        # 简单自增 ID（实际应用中可能用更大ID或随机）
                        new_user = {"id": len(data["User"]) + 1,"Name": input_text,"level": 0, "Plants": 0, "Card_slot": 0}
                        data["User"].append(new_user)
                        # ★ 同步更新内存变量
                        uid = new_user["id"]
                        name = new_user["Name"]
                        level = new_user["level"]
                        plants = new_user["Plants"]
                        card_slot = new_user["Card_slot"]
                        # ★ 写回文件
                        try:
                            with open("User/User.json", "w", encoding="utf-8") as f:
                                json.dump(data, f, indent=2, ensure_ascii=False)
                        except Exception as e:
                            print(f"保存用户数据失败: {e}")
                        scene = "Mune"
                elif point_in_convex_polygon(event.pos[0], event.pos[1], Create_User_Button_Right_transform):
                    Create_User_Button_Right_transform_x = 0
                    Create_User_Button_Right_transform_y = 0
                    scene = "Prompt_Create"
            elif scene == "Prompt_Create":
                if point_in_convex_polygon(event.pos[0], event.pos[1], Prompt_Create_Button_transform):
                    Prompt_Create_Button_transform_x = 0
                    Prompt_Create_Button_transform_y = 0
                    scene = "Create_User_Name"

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Chenge_User_Button_Transfrom) and scene == "Mune":
                scene = "Chenge_User"
        
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Chenge_User_Rename):
                Chenge_User_Rename_y = 2
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Chenge_User_Rename):
                Chenge_User_Rename_y = 0

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Chenge_User_Delete):
                Chenge_User_Delete_y = 2
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Chenge_User_Delete):
                Chenge_User_Delete_y = 0

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Chenge_User_Ok):
                Chenge_User_Ok_y = 2
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Chenge_User_Ok):
                Chenge_User_Ok_y = 0

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Chenge_User_Cancel):
                Chenge_User_Cancel_y = 2
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Chenge_User_Cancel):
                Chenge_User_Cancel_y = 0
                scene = "Mune"


        # 检测点击
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Tombstone_Button_Adventure_transform) and level == 0 and scene == "Mune":
                Tombstone_Button_Adventure_transform_x = 2
                Tombstone_Button_Adventure_transform_y = 2
            elif point_in_convex_polygon(event.pos[0], event.pos[1], Tombstone_Button_Adventure_1_transform) and level > 0 and scene == "Mune":
                Tombstone_Button_Adventure_transform_x = 2
                Tombstone_Button_Adventure_transform_y = 2
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Tombstone_Button_Adventure_transform) and level == 0 and scene == "Mune":
                Tombstone_Button_Adventure_transform_x = 0
                Tombstone_Button_Adventure_transform_y = 0
                scene = "Loading_Game"
            elif point_in_convex_polygon(event.pos[0], event.pos[1], Tombstone_Button_Adventure_1_transform) and level > 0 and scene == "Mune":
                Tombstone_Button_Adventure_transform_x = 0
                Tombstone_Button_Adventure_transform_y = 0
                scene = "Loading_Game"

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and scene == "Game" and pv.plant_set_h == 100:
            mx, my = pygame.mouse.get_pos()
            for i, slot in enumerate(pv.card_slots):
                if i < len(pv.player_plants):
                    slot["Card_slot"] = pv.player_plants[i]
            for slot in pv.card_slots:

                button_vertices = []
            
                

                for point in slot["Card_Button"]:
                    bx = point[0]
                    by = point[1]
                    button_vertices.append((bx, by))

                if point_in_convex_polygon(mx, my, button_vertices):
                    pv.selected_plant = slot["Card_slot"]
                    with open("Dome/PlantAnimation.json", "r", encoding="utf-8") as f:
                        plant_config = json.load(f)
                    if pv.selected_plant and pv.selected_plant in plant_config:
                        pv.cost = plant_config[pv.selected_plant].get("Sun_Cost", 0)
                    if pv.cost <= pv.level_sun:
                        if pv.Plant_Sound == True:
                            Set_Plant.play()
                            pv.Plant_Sound = False
                        print(f"选中了 {pv.selected_plant}")
                        
                    else:
                        pv.Plant_Sound = True
                        Set_Plant_two.play()
                    break

                with open("User/Plants_Transfrom.json", "r", encoding="utf-8") as f:
                        config = json.load(f)
                pv.grass_slots = config["Transfrom_Grass"]
                #print(pv.grass_slots)


        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1 and scene == "Game" and pv.plant_set_h == 100:
                if point_in_convex_polygon(mx, my, button_vertices):
                    pv.set_plant = True
                elif point_in_convex_polygon(mx, my, pv.Grass_One_Button):
                    Plant_Sount_Set = random.randint(0, 10)
                    for slot in pv.grass_slots:
                        if slot["Transfrom"] == pv.Grass_One_Button:
                            if slot["Name"] == "":
                                if Plant_Sount_Set <= 5 and pv.set_plant == True:
                                    Plant_one.play()
                                    pv.set_plant = False
                                elif pv.set_plant == True:
                                    Plant_two.play()
                                    pv.set_plant = False
                                pv.Plant_Sound = True
                            else:
                                pv.set_plant = False
                else:
                    pv.Plant_Sound = True
                    pv.set_plant = False
                
                

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 3 and scene == "Game" and pv.plant_set_h == 100 and pv.set_plant == True:
            pv.set_plant = False
            pv.Plant_Sound = True
            
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Tombstone_Button_Mini_Game_transform) and scene == "Mune":
                Tombstone_Button_Mini_Game_transform_x = 2
                Tombstone_Button_Mini_Game_transform_y = 2
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Tombstone_Button_Mini_Game_transform) and scene == "Mune":
                Tombstone_Button_Mini_Game_transform_x = 0
                Tombstone_Button_Mini_Game_transform_y = 0
                if level < 21:
                    # 这里可以添加进入小游戏界面的代码
                    print("未解锁")
                else:
                    scene = "Mini_Game_Mune"

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and scene == "Mini_Game_Mune":
            if point_in_convex_polygon(event.pos[0], event.pos[1], Mini_Game_Back_Button_transfrom):
                mini_game_btn_offset = 2
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1 and scene == "Mini_Game_Mune":
            if point_in_convex_polygon(event.pos[0], event.pos[1], Mini_Game_Back_Button_transfrom):
                scene = "Mune"
                mune_music = True
                Choose_Your_Seeds = True
                mini_game_btn_offset = 0

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Tombstone_Button_puzzle_transform) and scene == "Mune":
                Tombstone_Button_puzzle_transform_x = 2
                Tombstone_Button_puzzle_transform_y = 2
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Tombstone_Button_puzzle_transform) and scene == "Mune":
                Tombstone_Button_puzzle_transform_x = 0
                Tombstone_Button_puzzle_transform_y = 0
                if level < 32:
                    # 这里可以添加进入小游戏界面的代码
                    print("未解锁")
                else:
                    scene = "Puzzle_Mune"
                
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Tombstone_Button_survival_transform) and scene == "Mune":
                Tombstone_Button_survival_transform_x = 2
                Tombstone_Button_survival_transform_y = 2
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Tombstone_Button_survival_transform) and scene == "Mune":
                Tombstone_Button_survival_transform_x = 0
                Tombstone_Button_survival_transform_y = 0
                if level < 32:
                    # 这里可以添加进入小游戏界面的代码
                    print("未解锁")
                else:
                    scene = "Survival_Mune"
        
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Win_Button_Transfrom) and scene == "win":
                Win_Button_Transfrom_y = 2
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Win_Button_Transfrom) and scene == "win":
                Win_Button_Transfrom_y = 0
                scene = "Game"
            
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Win_Back_Mune_Button_Transfrom) and scene == "win":
                Win_Back_Mune_Button_x = 2
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if point_in_convex_polygon(event.pos[0], event.pos[1], Win_Back_Mune_Button_Transfrom) and scene == "win":
                Win_Back_Mune_Button_x = 0
                Music_Time = 1
                Loading_Mune_Music_Time = 300
                evillaugh_Time = 1
                pv.frame_hand = 0
                mune_music = True
                scene = "Mune"

        
        start_button_rect = pygame.Rect(500, 0, 50, 70)
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if start_button_rect.collidepoint(mouse_x, mouse_y):
                pygame.mixer.music.stop()
                pv.Window_Background_x = 0
                pv.Grass_Background_x = 0
                pv.ready_plant_time = 260
                pv.plant_set_h = 0
                pv.Window_Stop_two = 0
                pv.start_music_played = True
                pv.Choose_Your_Seeds = True
                pv.set_plant = False
                scene = "win"
                # 修改第一个用户的关卡
                # if data["User"]:
                #     data["User"][0]["level"] += 1
                #     if level == 5:
                #         pass
                #     elif level == 21:
                #         pass
                #     else:
                #         data["User"][0]["Plants"] += 1
                #             if Card_slot < 5:
                #                 data["User"][0]["Card_slot"] += 1
                #     if card_slot < 5:
                #         data["User"][0]["Card_slot"] += 1
                # with open("User/User.json", "w", encoding="utf-8") as f:
                #     json.dump(data, f, indent=2, ensure_ascii=False)
    