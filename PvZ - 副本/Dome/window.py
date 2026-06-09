import pygame
import json

# 导入窗口相关的函数和变量
from Dome.PublicVariable import *

# 定义窗口大小的函数，返回窗口的宽度和高度
def window_size():
    return window_width, window_height

# 加载并调整Logo_DopCop图像的大小
def Logo_DopCop():
    # 加载Logo_DopCop图像
    Logo_DopCop = pygame.image.load("images/Logo/Logo.png")
    # 调整Logo_DopCop图像的大小，使其适应窗口的中心显示
    Logo_DopCop = pygame.transform.scale(Logo_DopCop, (Logo_DopCop_Height, Logo_DopCop_Height))
    return Logo_DopCop

def Loading_Background():
    Loading_Background = pygame.image.load("images/Loading/titlescreen.jpg")
    Loading_Background = pygame.transform.scale(Loading_Background, window_size())
    return Loading_Background

def Loading_Background_Logo():
    Loading_Background_Logo = pygame.image.load("images/Logo/PvZ_Logo.png")
    Loading_Background_Logo = pygame.transform.scale(Loading_Background_Logo, (Loading_Background_Logo_Width, Loading_Background_Logo_Height))
    return Loading_Background_Logo

def Loading_Dirt():
    Loading_Dirt = pygame.image.load("images/Loading/LoadBar_dirt.png")
    Loading_Dirt = pygame.transform.scale(Loading_Dirt, (Loading_Dirt_Width, 54))
    return Loading_Dirt

def Loading_Grass():
    Loading_Grass = pygame.image.load("images/Loading/LoadBar_grass.png")
    Loading_Grass = pygame.transform.scale(Loading_Grass, (Loading_Grass_Width, 35))
    return Loading_Grass

def Loading_Cop():
    Loading_Cop = pygame.image.load("images/Loading/SodRollCap.png")
    Loading_Cop = pygame.transform.scale(Loading_Cop, (Loading_Cap_Height, 71))
    return Loading_Cop

def Mune_Background():
    Mune_Background = pygame.image.load("images/Mune/SelectorScreen_BG.jpg")
    Mune_Background = pygame.transform.scale(Mune_Background, window_size())
    return Mune_Background

def Mune_Tombstone():
    Mune_Tombstone = pygame.image.load("images/Mune/SelectorScreen_BG_Right.png")
    Mune_Tombstone = pygame.transform.scale(Mune_Tombstone, (730, 560))
    return Mune_Tombstone

def Mune_Tree():
    Mune_Tree = pygame.image.load("images/Mune/SelectorScreen_BG_Left.png")
    Mune_Tree = pygame.transform.scale(Mune_Tree, (476, 680))
    return Mune_Tree

def Mune_House():
    Mune_House = pygame.image.load("images/Mune/SelectorScreen_BG_Center.png")
    Mune_House = pygame.transform.scale(Mune_House, (720, 350))
    return Mune_House

def Tombstone_Button_Adventure():
    Tombstone_Button_Adventure = pygame.image.load("images/Mune/SelectorScreen_StartAdventure_Button1.png")
    Tombstone_Button_Adventure = pygame.transform.scale(Tombstone_Button_Adventure, (328, 146))
    return Tombstone_Button_Adventure

def Tombstone_Button_Adventure_Ray():
    Tombstone_Button_Adventure_Ray = pygame.image.load("images/Mune/SelectorScreen_StartAdventure_Highlight.png")
    Tombstone_Button_Adventure_Ray = pygame.transform.scale(Tombstone_Button_Adventure_Ray, (328, 146))
    return Tombstone_Button_Adventure_Ray

def Tombstone_Button_Adventure_Brightness():
    Tombstone_Button_Adventure_Brightness = pygame.image.load("images/Mune/SelectorScreen_Shadow_StartAdventure.png")
    Tombstone_Button_Adventure_Brightness = pygame.transform.scale(Tombstone_Button_Adventure_Brightness, (350, 150))
    return Tombstone_Button_Adventure_Brightness

def Tombstone_Button_Adventure_1():
    Tombstone_Button_Adventure_1 = pygame.image.load("images/Mune/SelectorScreen_Adventure_button.png")
    Tombstone_Button_Adventure_1 = pygame.transform.scale(Tombstone_Button_Adventure_1, (330, 120))
    return Tombstone_Button_Adventure_1

def Tombstone_Button_Adventure_1_Ray():
    Tombstone_Button_Adventure_1_Ray = pygame.image.load("images/Mune/SelectorScreen_Adventure_highlight.png")
    Tombstone_Button_Adventure_1_Ray = pygame.transform.scale(Tombstone_Button_Adventure_1_Ray, (330, 120))
    return Tombstone_Button_Adventure_1_Ray

def Tombstone_Button_Adventure_1_Brightness():
    Tombstone_Button_Adventure_1_Brightness = pygame.image.load("images/Mune/SelectorScreen_Shadow_Adventure.png")
    Tombstone_Button_Adventure_1_Brightness = pygame.transform.scale(Tombstone_Button_Adventure_1_Brightness, (337, 126))
    return Tombstone_Button_Adventure_1_Brightness

def Tombstone_Button_Mini_Game():
    Tombstone_Button_Mini_Game = pygame.image.load("images/Mune/SelectorScreen_Survival_button.png")
    Tombstone_Button_Mini_Game = pygame.transform.scale(Tombstone_Button_Mini_Game, (310, 135))
    return Tombstone_Button_Mini_Game

def Tombstone_Button_Mini_Game_Ray():
    Tombstone_Button_Mini_Game_Ray = pygame.image.load("images/Mune/SelectorScreen_Survival_highlight.png")
    Tombstone_Button_Mini_Game_Ray = pygame.transform.scale(Tombstone_Button_Mini_Game_Ray, (310, 135))
    return Tombstone_Button_Mini_Game_Ray

def Tombstone_Button_Mini_Game_Brightness():
    Tombstone_Button_Mini_Game_Brightness = pygame.image.load("images/Mune/SelectorScreen_Shadow_Survival.png")
    Tombstone_Button_Mini_Game_Brightness = pygame.transform.scale(Tombstone_Button_Mini_Game_Brightness, (318, 136))
    return Tombstone_Button_Mini_Game_Brightness

def Tombstone_Button_Puzzle():
    Tombstone_Button_Puzzle = pygame.image.load("images/Mune/SelectorScreen_Challenges_button.png")
    Tombstone_Button_Puzzle = pygame.transform.scale(Tombstone_Button_Puzzle, (284, 118))
    return Tombstone_Button_Puzzle

def Tombstone_Button_Puzzle_Ray():
    Tombstone_Button_Puzzle_Ray = pygame.image.load("images/Mune/SelectorScreen_Challenges_highlight.png")
    Tombstone_Button_Puzzle_Ray = pygame.transform.scale(Tombstone_Button_Puzzle_Ray, (284, 118))
    return Tombstone_Button_Puzzle_Ray

def Tombstone_Button_Puzzle_Brightness():
    Tombstone_Button_Puzzle_Brightness = pygame.image.load("images/Mune/SelectorScreen_Shadow_Challenge.png")
    Tombstone_Button_Puzzle_Brightness = pygame.transform.scale(Tombstone_Button_Puzzle_Brightness, (289, 127))
    return Tombstone_Button_Puzzle_Brightness

def Tombstone_Button_Survival():
    Tombstone_Button_Survival = pygame.image.load("images/Mune/SelectorScreen_Vasebreaker_button.png")
    Tombstone_Button_Survival = pygame.transform.scale(Tombstone_Button_Survival, (266, 123))
    return Tombstone_Button_Survival

def Tombstone_Button_Survival_Ray():
    Tombstone_Button_Survival_Ray = pygame.image.load("images/Mune/SelectorScreen_vasebreaker_highlight.png")
    Tombstone_Button_Survival_Ray = pygame.transform.scale(Tombstone_Button_Survival_Ray, (266, 123))
    return Tombstone_Button_Survival_Ray

def Tombstone_Button_Survival_Brightness():
    Tombstone_Button_Survival_Brightness = pygame.image.load("images/Mune/SelectorScreen_Shadow_ZenGarden.png")
    Tombstone_Button_Survival_Brightness = pygame.transform.scale(Tombstone_Button_Survival_Brightness, (269, 127))
    return Tombstone_Button_Survival_Brightness

def Flower_Button_POTIONS():
    Flower_Button_POTIONS = pygame.image.load("images/Mune/SelectorScreen_Options1.png")
    Flower_Button_POTIONS = pygame.transform.scale(Flower_Button_POTIONS, (81, 31))
    return Flower_Button_POTIONS

def Flower_Button_POTIONS_Brightness():
    Flower_Button_POTIONS_Brightness = pygame.image.load("images/Mune/SelectorScreen_Options2.png")
    Flower_Button_POTIONS_Brightness = pygame.transform.scale(Flower_Button_POTIONS_Brightness, (81, 31))
    return Flower_Button_POTIONS_Brightness

def Flower_Button_HELP():
    Flower_Button_HELP = pygame.image.load("images/Mune/SelectorScreen_Help1.png")
    Flower_Button_HELP = pygame.transform.scale(Flower_Button_HELP, (48, 22))
    return Flower_Button_HELP

def Flower_Button_HELP_Brightness():
    Flower_Button_HELP_Brightness = pygame.image.load("images/Mune/SelectorScreen_Help2.png")
    Flower_Button_HELP_Brightness = pygame.transform.scale(Flower_Button_HELP_Brightness, (48, 22))
    return Flower_Button_HELP_Brightness

def Flower_Button_QUIT():
    Flower_Button_QUIT = pygame.image.load("images/Mune/SelectorScreen_Quit1.png")
    Flower_Button_QUIT = pygame.transform.scale(Flower_Button_QUIT, (47, 27))
    return Flower_Button_QUIT

def Flower_Button_QUIT_Brightness():
    Flower_Button_QUIT_Brightness = pygame.image.load("images/Mune/SelectorScreen_Quit2.png")
    Flower_Button_QUIT_Brightness = pygame.transform.scale(Flower_Button_QUIT_Brightness, (47, 27))
    return Flower_Button_QUIT_Brightness

def User_Name():
    User_Name = pygame.image.load("images/Mune/SelectorScreen_WoodSign1.png")
    User_Name = pygame.transform.scale(User_Name, (293, 150))
    return User_Name

def User_Name_Chenge_Button():
    User_Name_Chenge_Button = pygame.image.load("images/Mune/SelectorScreen_WoodSign2.png")
    User_Name_Chenge_Button = pygame.transform.scale(User_Name_Chenge_Button, (291, 71))
    return User_Name_Chenge_Button

def User_Name_Chenge_Button_Ray():
    User_Name_Chenge_Button_Ray = pygame.image.load("images/Mune/SelectorScreen_WoodSign2_press.png")
    User_Name_Chenge_Button_Ray = pygame.transform.scale(User_Name_Chenge_Button_Ray, (291, 71))
    return User_Name_Chenge_Button_Ray

def Wood():
    Wood = pygame.image.load("images/Mune/SelectorScreen_WoodSign3.png")
    Wood = pygame.transform.scale(Wood, (92, 40))
    return Wood

def Create_User_One():
    Create_User_One = pygame.image.load("images/Create/dialog_header.png")
    Create_User_One = pygame.transform.scale(Create_User_One, (187, 64))
    return Create_User_One

def Create_User_two():
    Create_User_two = pygame.image.load("images/Create/dialog_topmiddle.png")
    Create_User_two = pygame.transform.scale(Create_User_two, (93, 97))
    return Create_User_two

def Create_User_two_left():
    Create_User_two_left = pygame.image.load("images/Create/dialog_topleft.png")
    Create_User_two_left = pygame.transform.scale(Create_User_two_left, (107, 97))
    return Create_User_two_left

def Create_User_two_right():
    Create_User_two_right = pygame.image.load("images/Create/dialog_topright.png")
    Create_User_two_right = pygame.transform.scale(Create_User_two_right, (120, 97))
    return Create_User_two_right

def Create_User_Three():
    Create_User_Three = pygame.image.load("images/Create/dialog_centermiddle.png")
    Create_User_Three = pygame.transform.scale(Create_User_Three, (93, 57))
    return Create_User_Three

def Create_User_Three_Left():
    Create_User_Three_Left = pygame.image.load("images/Create/dialog_centerleft.png")
    Create_User_Three_Left = pygame.transform.scale(Create_User_Three_Left, (107, 57))
    return Create_User_Three_Left

def Create_User_Three_Right():
    Create_User_Three_Right = pygame.image.load("images/Create/dialog_centerright.png")
    Create_User_Three_Right = pygame.transform.scale(Create_User_Three_Right, (117, 57))
    return Create_User_Three_Right

def Create_User_Four():
    Create_User_Four = pygame.image.load("images/Create/dialog_bottommiddle.png")
    Create_User_Four = pygame.transform.scale(Create_User_Four, (93, 114))
    return Create_User_Four

def Create_User_Four_Left():
    Create_User_Four_Left = pygame.image.load("images/Create/dialog_bottomleft.png")
    Create_User_Four_Left = pygame.transform.scale(Create_User_Four_Left, (107, 112))
    return Create_User_Four_Left

def Create_User_Four_Right():
    Create_User_Four_Right = pygame.image.load("images/Create/dialog_bottomright.png")
    Create_User_Four_Right = pygame.transform.scale(Create_User_Four_Right, (120, 114))
    return Create_User_Four_Right

def Create_User_Five():
    Create_User_Five = pygame.image.load("images/Create/dialog_bigbottommiddle.png")
    Create_User_Five = pygame.transform.scale(Create_User_Five, (93, 150))
    return Create_User_Five

def Create_User_Five_Left():
    Create_User_Five_Left = pygame.image.load("images/Create/dialog_bigbottomleft.png")
    Create_User_Five_Left = pygame.transform.scale(Create_User_Five_Left, (107, 148))
    return Create_User_Five_Left

def Create_User_Five_Right():
    Create_User_Five_Right = pygame.image.load("images/Create/dialog_bigbottomright.png")
    Create_User_Five_Right = pygame.transform.scale(Create_User_Five_Right, (120, 150))
    return Create_User_Five_Right

def Prompt_Font():
    Prompt_Font = pygame.image.load("images/Create/Prompt_Font.png")
    Prompt_Font = pygame.transform.scale(Prompt_Font, (245, 68))
    return Prompt_Font

def Prompt_Font_one():
    Prompt_Font_one = pygame.image.load("images/Create/Prompt_Font1.png")
    Prompt_Font_one = pygame.transform.scale(Prompt_Font_one, (421, 110))
    return Prompt_Font_one

def Button():
    Button = pygame.image.load("images/Create/button_middle.png")
    Button = pygame.transform.scale(Button, (46, 46))
    return Button

def Button_Left():
    Button_Left = pygame.image.load("images/Create/button_left.png")
    Button_Left = pygame.transform.scale(Button_Left, (36, 46))
    return Button_Left

def Button_Right():
    Button_Right = pygame.image.load("images/Create/button_right.png")
    Button_Right = pygame.transform.scale(Button_Right, (35, 46))
    return Button_Right

def Input_Name():
    Input_Name = pygame.image.load("images/Create/editbox.gif").convert_alpha()
    Input_Name = pygame.transform.scale(Input_Name, (75, 35))
    return Input_Name

def Cloud_one():
    Cloud_one = pygame.image.load("images/Mune/SelectorScreen_Cloud1.png").convert_alpha()
    Cloud_one = pygame.transform.scale(Cloud_one, (220, 206))
    return Cloud_one

def Brightness():
    Brightness = pygame.image.load("images/plantshadow.png").convert_alpha()
    Brightness = pygame.transform.scale(Brightness, (86, 36))
    return Brightness

def Challenge_Background():
    Challenge_Background = pygame.image.load("Images/Mune/Challenge_Background.jpg")
    Challenge_Background = pygame.transform.scale(Challenge_Background, window_size())
    return Challenge_Background

def Button2():
    Button2 = pygame.image.load("Images/Mune/SeedChooser_Button2.png")
    Button2 = pygame.transform.scale(Button2, (111, 26))
    return Button2

def Button2_Ray():
    Button2_Ray = pygame.image.load("Images/Mune/SeedChooser_Button2_Glow.png")
    Button2_Ray = pygame.transform.scale(Button2_Ray, (111, 26))
    return Button2_Ray

def Adventure_Win():
    Adventure_Win = pygame.image.load("Images/Play/AwardScreen_Back.jpg")
    Adventure_Win = pygame.transform.scale(Adventure_Win, window_size())
    return Adventure_Win

def Adventure_Win_button():
    Adventure_Win_button = pygame.image.load("Images/Play/SeedChooser_Button.png")
    Adventure_Win_button = pygame.transform.scale(Adventure_Win_button, (Win_Button_x, 42))
    return Adventure_Win_button

def Adventure_Win_button_Ray():
    Adventure_Win_button_Ray = pygame.image.load("Images/Play/SeedChooser_Button_Glow.png")
    Adventure_Win_button_Ray = pygame.transform.scale(Adventure_Win_button_Ray, (Win_Button_x, 42))
    return Adventure_Win_button_Ray

def Card():
    Card = pygame.image.load("Images/Play/SeedPacket_Larger.png")
    Card = pygame.transform.scale(Card, (100, 140))
    return Card
























def Day_Background():
    Day_Background = pygame.image.load("images/Play/background1unsodded.jpg")
    Day_Background = pygame.transform.scale(Day_Background, (Day_Background_Height, Day_Background_Width))
    return Day_Background

def Grass_Background_one():
    Grass_Background_one = pygame.image.load("images/Play/sod1row.png")
    Grass_Background_one = pygame.transform.scale(Grass_Background_one, (771, 127))
    return Grass_Background_one

def Grass_Background_three():
    Grass_Background_three = pygame.image.load("images/Play/sod3row.png")
    Grass_Background_three = pygame.transform.scale(Grass_Background_three, (771, 355))
    return Grass_Background_three

def Grass_Background_five():
    Grass_Background_five = pygame.image.load("images/Play/background1.jpg")
    Grass_Background_five = pygame.transform.scale(Grass_Background_five, (Day_Background_Height, Day_Background_Width))
    return Grass_Background_five

def Ready_Font():
    Ready_Font = pygame.image.load("images/Play/StartReady.png")
    Ready_Font = pygame.transform.scale(Ready_Font, (Play_font_x, Play_font_y))
    return Ready_Font

def Set_Font():
    Set_Font = pygame.image.load("images/Play/StartSet.png")
    Set_Font = pygame.transform.scale(Set_Font, (Play_font_x, Play_font_y))
    return Set_Font

def Plant_Font():
    Plant_Font = pygame.image.load("images/Play/StartPlant.png")
    Plant_Font = pygame.transform.scale(Plant_Font, (Play_font_x, Play_font_y))
    return Plant_Font

def Plants_Set_one():
    Plants_Set_one = pygame.image.load("images/Play/SeedBank.png")
    Plants_Set_one = pygame.transform.scale(Plants_Set_one, (446, 87))
    return Plants_Set_one

def Plant_Crad():
    Plant_Crad = pygame.image.load("images/Play/SeedPacket_Larger.png")
    Plant_Crad = pygame.transform.scale(Plant_Crad, (50, 70))
    return Plant_Crad

def Weed_Trimmer():
    Weed_Trimmer = pygame.image.load("images/Play/WeedTrimmer.png")
    Weed_Trimmer = pygame.transform.scale(Weed_Trimmer, (90, 80))
    return Weed_Trimmer

def Plant_Crad_Silhouette():
    Plant_Crad_Silhouette = pygame.image.load("images/Play/SeedPacketSilhouette.png")
    Plant_Crad_Silhouette = pygame.transform.scale(Plant_Crad_Silhouette, (50, 70))
    return Plant_Crad_Silhouette

def Plant_Crad_Cooling():
    Plant_Crad_Cooling = pygame.image.load("images/Play/SeedPacket_Larger_Coolling.png")
    Plant_Crad_Cooling = pygame.transform.scale(Plant_Crad_Cooling, (50, 70))
    return Plant_Crad_Cooling

def load_plant_card_images():
    with open("Dome/PlantAnimation.json", "r", encoding="utf-8") as f:
        plant_config = json.load(f)
    
    card_images = {}
    for plant_name, plant_data in plant_config.items():
        path = plant_data.get("Image_Address", "")
        size = plant_data.get("Image_Size", None)
        if not path:
            print(f"警告：{plant_name} 没有卡片图片路径")
            card_images[plant_name] = None
            continue
        
        try:
            img = pygame.image.load(path).convert_alpha()
        except pygame.error as e:
            print(f"加载 {plant_name} 卡片失败：{e}")
            card_images[plant_name] = None
            continue
        
        card_images[plant_name] = img
        
    return card_images
    
