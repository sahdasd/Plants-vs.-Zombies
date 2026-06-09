import pygame
Loading_Mune_music = pygame.mixer.Sound("Music/evillaugh.ogg")
Lose_music = pygame.mixer.Sound("Music/losemusic.ogg")
Ready_Plant = pygame.mixer.Sound("Music/readysetplant.ogg")
Set_Plant = pygame.mixer.Sound("Music/seedlift.ogg")
Set_Plant_two = pygame.mixer.Sound("Music/pause.ogg")
Plant_one = pygame.mixer.Sound("Music/Plant.ogg")
Plant_two = pygame.mixer.Sound("Music/Plant2.ogg")
# 导入音乐相关的函数和变量
def Game_music():
    pygame.mixer.music.load("Music/PvZ.mp3")
    pygame.mixer.music.play(-1)

def Grass_Walk():
    pygame.mixer.music.load("Music/GrassWalk.mp3")
    pygame.mixer.music.play(-1)

def Choose_Plant():
    pygame.mixer.music.load("Music/ChoosePlant.mp3")
    pygame.mixer.music.play(-1)