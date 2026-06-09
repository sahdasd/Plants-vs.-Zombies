from Dome.Images import *
from Dome.Music import *
import Dome.PublicVariable as pv

def Level_4(window):
    x = (6 / 121) * (pv.Window_Background_x) ** 2 + (1320 / 121) * (pv.Window_Background_x)

    if pv.Choose_Your_Seeds == True:
        Choose_Plant()
        pv.Choose_Your_Seeds = False
    
    

    if pv.Window_Stop_one <= Window_Stop_Time:
        pv.Window_Stop_one += 1
    else:
        if 0 >= pv.Window_Background_x > -110:
            pv.Window_Background_x -= Window_Background_x_Speed
        else:
            if pv.Window_Stop_two <= Window_Stop_Time:
                pv.Window_Stop_two += 1
            else:
                if -110 >= pv.Window_Background_x >= -197.5:
                    pv.Window_Background_x -= Window_Background_x_Speed
                if pv.Window_Background_x < -197.5:
                    pv.Grass_Background_x += Grass_Background_x_Speed
                if pv.Grass_Background_x >= 771:
                    pv.ready_plant_time -= 1
                    if pv.start_music_played == True:
                        pygame.mixer.music.fadeout(2000)
                        Ready_Plant.play()
                        pv.start_music_played = False
                    elif pv.ready_plant_time == 100:
                        Grass_Walk()


    #print(Window_Stop_two)
    window.blit(day_background, (x, 0))
    window.blit(grass_background_three, (237 + x, 150))
    window.blit(grass_background_five, (x, 0), area = pygame.Rect(0, 0, 210 + pv.Grass_Background_x, 600))
    if pv.Grass_Background_x >= 771:
        if pv.plant_set_h < 100:
            pv.plant_set_h += 10
        trim_scaled = pygame.transform.rotozoom(weed_trimmer, 0, 0.9)
        window.blit(plants_set_one, (10, -100 + pv.plant_set_h))
        window.blit(trim_scaled, (-130 + pv.plant_set_h, 118))
        window.blit(trim_scaled, (-130 + pv.plant_set_h, 218))
        window.blit(trim_scaled, (-130 + pv.plant_set_h, 318))
        window.blit(trim_scaled, (-130 + pv.plant_set_h, 418))
        window.blit(trim_scaled, (-130 + pv.plant_set_h, 518))
        if 260 > pv.ready_plant_time > 225:
            Font_1 = pygame.transform.rotozoom(ready_font, 0, 1)
            window.blit(Font_1, (pv.Play_font_transfrom_x, pv.Play_font_transfrom_y))
        elif 225 > pv.ready_plant_time > 195:
            Font_2 = pygame.transform.rotozoom(set_font, 0, 1)
            window.blit(Font_2, (pv.Play_font_transfrom_x, pv.Play_font_transfrom_y))
        elif 195 > pv.ready_plant_time > 100:
            Font_3 = pygame.transform.rotozoom(plant_font, 0, 1)
            window.blit(Font_3, (pv.Play_font_transfrom_x, pv.Play_font_transfrom_y))

