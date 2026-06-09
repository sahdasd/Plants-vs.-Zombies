from Dome.Images import *
from Dome.Music import *
from Dome.ZombieAnimation import *
from Dome.PlantAnimation import *
from Dome.ContinuumBold14Font import *
from Dome.Pico129Font import *

import Dome.PublicVariable as pv

font_14_black = ContinuumBold14Font(color=(0, 0, 0))

font_pico129 = Pico129Font(color=(0, 0, 0))

zombie = Zombie_Animation()

pv.player_plants = ["Peashooter", "SunFlower"]

def Level_1(window):

    if not hasattr(Level_1, 'plants'):
        # 读取草坪数据
        with open("User/Plants_Transfrom.json", "r", encoding="utf-8") as f:
            grass_config = json.load(f)
        # 读取草坪数据...
        pv.grass_slots = grass_config["Transfrom_Grass"]

        # 加载植物帧
        if not hasattr(Level_1, 'plant_frames'):
            Level_1.plant_frames = load_all_plant_frames()

        # 初始化植物列表
        Level_1.plants = []
        for slot in pv.grass_slots:
            name = slot.get("Name")
            if name and name not in ("null", ""):
                verts = slot["Transfrom"]
                if verts:
                    plant = create_plant_instance(name, verts[0][0], verts[0][1], Level_1.plant_frames)
                    Level_1.plants.append(plant)

        # ★ 把植物列表和帧字典存到公共变量
        pv.plants = Level_1.plants
        pv.plant_frames = Level_1.plant_frames


    mouse_x, mouse_y = pygame.mouse.get_pos()

    x = (6 / 121) * (pv.Window_Background_x) ** 2 + (1320 / 121) * (pv.Window_Background_x)

    with open("User/level.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    with open("Dome/PlantAnimation.json", "r", encoding="utf-8") as f:
        plant_config = json.load(f)

    sun_number = data.get("Sun_Number", "")

    if sun_number == "":
        if pv.Choose_Your_Seeds == True:
            Choose_Plant()
        pv.Choose_Your_Seeds = False
        pv.level_sun = 100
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
                    if pv.Grass_Background_x >= 600:
                        pv.ready_plant_time -= 1
                        if pv.start_music_played == True:
                            pygame.mixer.music.fadeout(2000)
                            pv.start_music_played = False
                        elif pv.ready_plant_time == 100:
                            Grass_Walk()
                            
                        
        window.blit(day_background, (x, 0))
        #pygame.Rect 的四个参数依次是：左边距、上边距、宽度、高度。
        window.blit(grass_background_one, (23, 265), area = pygame.Rect(0, 0, pv.Grass_Background_x, 150))
        # 以后可以在这里加入植物、僵尸等更新逻辑
        if pv.Grass_Background_x >= 800:
            if pv.plant_set_h < 100:
                pv.plant_set_h += 10
            window.blit(plants_set_one, (10, -100 + pv.plant_set_h))
            sun_number = font_14_black.render(str(pv.level_sun) + "_")
            sun_surface = font_14_black.render(str(pv.level_sun))
            pixel_width = sun_surface.get_width()
            level_sun_x = (90 - pixel_width) // 2
            window.blit(sun_number, (level_sun_x, -45 + pv.plant_set_h))

            card_slots = Get_Card()
            # ★ 在这里给 Card_slot 赋值 ★
            for i, slot in enumerate(card_slots):
                if i < len(pv.player_plants):
                    slot["Card_slot"] = pv.player_plants[i]
            for slot in card_slots:
                window.blit(plant_crad_silhouette, (slot["transfrom_x"], slot["transfrom_y"] + pv.plant_set_h))
                window.blit(plant_crad, (slot["transfrom_x"], slot["transfrom_y"] + pv.plant_set_h))
                rotated3 = pygame.transform.rotozoom(plant_card_images[slot["Card_slot"]], 0, 0.5)
                window.blit(rotated3, (slot["transfrom_x"] + 6, slot["transfrom_y"] + pv.plant_set_h + 8))
            for slot in card_slots:
                plant_name = slot["Card_slot"]
                if plant_name and plant_name in plant_config:
                    pv.sun_cost = plant_config[plant_name].get("Sun_Cost", 0)
                    Plant_Sun = font_pico129.render(str(pv.sun_cost))
                    Plant_Sun_L = Plant_Sun.get_width()
                else:
                    pv.sun_cost = 0
                window.blit(Plant_Sun, (slot["transfrom_x"] + ((50 - Plant_Sun_L) // 2), slot["transfrom_y"] + pv.plant_set_h + 55))
                if pv.level_sun < pv.sun_cost or pv.plant_set_h < 100 or (pv.selected_plant == plant_name and pv.set_plant == True):
                    window.blit(plant_crad_cooling, (slot["transfrom_x"], slot["transfrom_y"] + pv.plant_set_h))
            trim_scaled = pygame.transform.rotozoom(weed_trimmer, 0, 0.9)
            window.blit(trim_scaled, (-140 + pv.plant_set_h, 310))
                
            if pv.set_plant == True and pv.cost <= pv.level_sun:
                with open("User/Plants_Grass.json", "r", encoding="utf-8") as f:
                    level_data = json.load(f)
                grass_one = level_data["Grass"][18:27]
                for point in grass_one:
                    pv.Grass_One_Button = [point[0], point[1], point[2], point[3]]
                    if point_in_convex_polygon(mouse_x, mouse_y, pv.Grass_One_Button):
                        #print (pv.Grass_One_Button)
                        break

                for slot in pv.grass_slots:
                    if slot["Transfrom"] == pv.Grass_One_Button:
                        plant_name = slot["Name"]
                        #print(plant_name)
                        break
                    
                if point_in_convex_polygon(mouse_x, mouse_y, pv.Grass_One_Button) and plant_name == "":
                    # 获取原始图片
                    img = plant_card_images[pv.selected_plant]
                    # 创建一个半透明的副本
                    transparent_img = img.copy()
                    transparent_img.set_alpha(128)   # 0~255，128 为半透明
                    window.blit(transparent_img, (point[0], point[1]))
                
                window.blit(plant_card_images[pv.selected_plant], (mouse_x - 40, mouse_y - 40))

            # 在 Level_1 的绘制部分，背景已经画完，卡槽也已画好
            now = pygame.time.get_ticks()
            for plant in pv.plants:
                if now - plant["last_update"] > 100:
                    plant["frame_index"] = (plant["frame_index"] + 1) % len(plant["frames"])
                    plant["last_update"] = now
                current_frame = plant["frames"][plant["frame_index"]]
                window.blit(brightness, (plant["x"] - 5, plant["y"] + 50))
                window.blit(current_frame, (plant["x"], plant["y"]))
        
        # 遍历每只僵尸，更新帧索引并绘制
        if pv.Window_Background_x >= -300:
            zombie.sort(key=lambda z: z["y"])
            for z in zombie:
                # 每5帧切换一次
                if (pv.clock_time % 5) == 0:
                    z["frame_index"] = (z["frame_index"] + 1) % len(z["frames"])
                # 无论是否切换，始终绘制当前帧
                frame = z["frames"][z["frame_index"]]
                fw, fh = frame.get_width(), frame.get_height()

                # 计算影子位置
                shadow_x = z["x"] + x + fw // 2 - brightness.get_width() // 2
                shadow_y = z["y"] + fh - brightness.get_height()

                # 画影子
                window.blit(brightness, (shadow_x + 35, shadow_y - 10))
                window.blit(z["frames"][z["frame_index"]], (z["x"] + x, z["y"]))


    else:
        if pv.Choose_Your_Seeds == True:
            Grass_Walk()
        pv.Choose_Your_Seeds = False
        pv.level_sun = int(sun_number)
        pv.plant_set_h = 100
        window.blit(day_background, (-220, 0))
        #pygame.Rect 的四个参数依次是：左边距、上边距、宽度、高度。
        window.blit(grass_background_one, (18, 265))
        # 以后可以在这里加入植物、僵尸等更新逻辑
        if pv.plant_set_h < 100:
                pv.plant_set_h += 10
        window.blit(plants_set_one, (10, -100 + pv.plant_set_h))
        sun_number = font_14_black.render(str(pv.level_sun) + "_")
        sun_surface = font_14_black.render(str(pv.level_sun))
        pixel_width = sun_surface.get_width()
        level_sun_x = (90 - pixel_width) // 2
        window.blit(sun_number, (level_sun_x, -45 + pv.plant_set_h))

        card_slots = Get_Card()
        # ★ 在这里给 Card_slot 赋值 ★
        for i, slot in enumerate(card_slots):
            if i < len(pv.player_plants):
                slot["Card_slot"] = pv.player_plants[i]
        for slot in card_slots:
            window.blit(plant_crad_silhouette, (slot["transfrom_x"], slot["transfrom_y"] + pv.plant_set_h))
            window.blit(plant_crad, (slot["transfrom_x"], slot["transfrom_y"] + pv.plant_set_h))
            rotated3 = pygame.transform.rotozoom(plant_card_images[slot["Card_slot"]], 0, 0.5)
            window.blit(rotated3, (slot["transfrom_x"] + 6, slot["transfrom_y"] + pv.plant_set_h + 8))
        for slot in card_slots:
            plant_name = slot["Card_slot"]
            if plant_name and plant_name in plant_config:
                pv.sun_cost = plant_config[plant_name].get("Sun_Cost", 0)
                Plant_Sun = font_pico129.render(str(pv.sun_cost))
                Plant_Sun_L = Plant_Sun.get_width()
            else:
                pv.sun_cost = 0
            window.blit(Plant_Sun, (slot["transfrom_x"] + ((50 - Plant_Sun_L) // 2), slot["transfrom_y"] + pv.plant_set_h + 55))
            if pv.level_sun < pv.sun_cost or pv.plant_set_h < 100 or (pv.selected_plant == plant_name and pv.set_plant == True):
                window.blit(plant_crad_cooling, (slot["transfrom_x"], slot["transfrom_y"] + pv.plant_set_h))
        trim_scaled = pygame.transform.rotozoom(weed_trimmer, 0, 0.9)
        window.blit(trim_scaled, (-140 + pv.plant_set_h, 310))
            
        if pv.set_plant == True and pv.cost <= pv.level_sun:
            with open("User/Plants_Grass.json", "r", encoding="utf-8") as f:
                level_data = json.load(f)
            grass_one = level_data["Grass"][18:27]
            for point in grass_one:
                pv.Grass_One_Button = [point[0], point[1], point[2], point[3]]
                if point_in_convex_polygon(mouse_x, mouse_y, pv.Grass_One_Button):
                    #print (pv.Grass_One_Button)
                    break

            for slot in pv.grass_slots:
                if slot["Transfrom"] == pv.Grass_One_Button:
                    plant_name = slot["Name"]
                    #print(plant_name)
                    break
                
            if point_in_convex_polygon(mouse_x, mouse_y, pv.Grass_One_Button) and plant_name == "":
                # 获取原始图片
                img = plant_card_images[pv.selected_plant]
                # 创建一个半透明的副本
                transparent_img = img.copy()
                transparent_img.set_alpha(128)   # 0~255，128 为半透明
                window.blit(transparent_img, (point[0], point[1]))
            
            window.blit(plant_card_images[pv.selected_plant], (mouse_x - 40, mouse_y - 40))

        # 在 Level_1 的绘制部分，背景已经画完，卡槽也已画好
        now = pygame.time.get_ticks()
        for plant in pv.plants:
            if now - plant["last_update"] > 100:
                plant["frame_index"] = (plant["frame_index"] + 1) % len(plant["frames"])
                plant["last_update"] = now
            current_frame = plant["frames"][plant["frame_index"]]
            window.blit(brightness, (plant["x"] - 5, plant["y"] + 50))
            window.blit(current_frame, (plant["x"], plant["y"]))
            
        
