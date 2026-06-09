import pygame

FONT_IMAGE_PATH = "images/ContinuumBold14.gif"

CHAR_LIST = [
    'A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P',
    'Q','R','S','T','U','V','W','X','Y','Z',
    'a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p',
    'q','r','s','t','u','v','w','x','y','z',
    '0','1','2','3','4','5','6','7','8','9',
    '~','`','!','@','#','$','%','^','&','*','(',')','-','_','=','+',
    '[',']',';',':',"'",'"',',','<','.','>','/','?',' '
]

WIDTH_LIST = [
    11,12,10,11,10,10,12,11, 5, 6,10,10,15,12,11,11,
    11,11,10, 9,11,11,16,11,12,10,
    10,10, 8,10,10, 6,10,10, 4, 4,10, 4,14,10,11,10,10, 5, 9, 5,10,10,
    13, 9,10,10,12,11,11,11,11,12,11,11,11,11,11,
     7, 5,14,13, 9,17,11,13, 8, 6, 6, 6,10,13,11, 4, 5,
     5, 5, 4, 6, 5,10, 4,11,11,10,
     5   # 空格宽度
]

RECT_LIST = [
    (0,0,21,26),(23,0,18,26),(43,0,17,26),(62,0,18,26),(82,0,17,26),(101,0,17,26),(120,0,18,26),(140,0,18,26),
    (160,0,11,26),(173,0,13,26),(188,0,19,26),(209,0,17,26),(228,0,21,26),(251,0,18,26),(271,0,18,26),(291,0,18,26),
    (311,0,18,26),(331,0,18,26),(351,0,17,26),(370,0,17,26),(389,0,18,26),(409,0,21,26),(432,0,24,26),(458,0,21,26),
    (481,0,20,26),(503,0,18,26),
    (523,0,17,26),(542,0,17,26),(561,0,16,26),(579,0,17,26),(598,0,17,26),(617,0,13,26),(632,0,17,26),(651,0,17,26),
    (670,0,12,26),(684,0,14,26),(700,0,17,26),(719,0,12,26),(733,0,21,26),(756,0,17,26),(775,0,17,26),(794,0,17,26),
    (813,0,17,26),(832,0,13,26),(847,0,17,26),(866,0,13,26),(881,0,17,26),(900,0,19,26),(921,0,22,26),(945,0,18,26),
    (965,0,17,26),(984,0,17,26),(1003,0,22,26),(1023,0,12,26),(1037,0,17,26),(1056,0,17,26),(1075,0,17,26),(1094,0,18,26),
    (1114,0,18,26),(1134,0,18,26),(1154,0,18,26),(1174,0,18,26),(1194,0,17,26),(1213,0,13,26),(1228,0,12,26),(1242,0,21,26),
    (1265,0,21,26),(1288,0,17,26),(1307,0,24,26),(1333,0,17,26),(1352,0,20,26),(1374,0,16,26),(1392,0,13,26),(1407,0,13,26),
    (1422,0,14,26),(1438,0,19,26),(1459,0,20,26),(1481,0,18,26),(1501,0,12,26),(1515,0,12,26),(1529,0,13,26),(1544,0,12,26),
    (1558,0,11,26),(1571,0,14,26),(1587,0,12,26),(1601,0,19,26),(1622,0,12,26),(1636,0,19,26),(1657,0,19,26),(1678,0,17,26),
    (0,0,5,26)   # 空格矩形（不会实际绘制）
]

OFFSET_LIST = [
    (-1,5),(1,5),(0,5),(0,5),(1,5),(1,5),(1,5),(0,5),(1,5),(0,5),(0,5),(1,5),(1,5),(1,5),(0,5),(0,5),
    (0,5),(0,5),(0,5),(0,5),(0,5),(-1,5),(0,5),(-1,5),(0,5),(0,5),(0,5),(0,5),(0,5),(1,5),(1,5),(1,5),
    (0,5),(0,5),(0,5),(-1,5),(1,5),(0,5),(1,5),(1,5),(1,5),(0,5),(0,5),(0,5),(0,5),(1,5),(1,5),(0,5),
    (0,5),(0,5),(1,5),(1,5),(1,5),(3,5),(1,5),(1,5),(1,5),(1,5),(0,5),(0,5),(0,5),(1,5),(1,5),(0,5),
    (0,5),(0,5),(0,5),(0,5),(1,5),(1,5),(0,5),(0,5),(1,5),(0,5),(0,5),(-1,5),(0,5),(0,5),(0,5),(1,5),
    (0,5),(0,5),(0,5),(0,5),(0,5),(-1,5),(0,5),(0,5),(0,5),(0,5),
    (0,5)   # 空格偏移
]

class ContinuumBold14Font:
    def __init__(self, color=None, remove_black=True):
        raw = pygame.image.load(FONT_IMAGE_PATH)
        if remove_black:
            raw = raw.convert()               # 去掉 alpha，准备使用 colorkey
            raw.set_colorkey((0, 0, 0))       # 把纯黑变成透明
        self.image = raw.convert_alpha()
        self.char_map = {ch: i for i, ch in enumerate(CHAR_LIST)}
        self.widths = WIDTH_LIST
        self.rects = RECT_LIST
        self.offsets = OFFSET_LIST
        self.color = color

    def render(self, text, color=None):
        if not text:
            return pygame.Surface((0, 0), pygame.SRCALPHA)

        use_color = color if color is not None else self.color

        # 计算总宽度，同时统计最大负偏移量（向左偏移的最大值）
        total_width = 0
        min_offset_x = 0
        for ch in text:
            if ch == ' ':
                total_width += 5
                continue
            idx = self.char_map.get(ch)
            if idx is not None:
                total_width += self.widths[idx]
                offset_x = self.offsets[idx][0]
                if offset_x < min_offset_x:
                    min_offset_x = offset_x

        # 左偏移补偿值：如果最小偏移是负数，则增加等量的宽度
        left_padding = -min_offset_x if min_offset_x < 0 else 0
        total_width += left_padding

        height = 26
        surf = pygame.Surface((total_width, height), pygame.SRCALPHA)
        surf.fill((0, 0, 0, 0))

        x = left_padding  # 起始绘制点右移
        for ch in text:
            if ch == ' ':
                x += 5
                continue
            idx = self.char_map.get(ch)
            if idx is None:
                continue
            rect = self.rects[idx]
            width = self.widths[idx]
            offset = self.offsets[idx]

            char_img = self.image.subsurface(rect)
            if use_color is not None:
                char_img = self._apply_color(char_img, use_color)

            # 绘制时使用原始偏移加上左补偿
            surf.blit(char_img, (x + offset[0], offset[1]))
            x += width

        return surf

    def _apply_color(self, image, color):
        if color == (255, 255, 255):
            return image
        colored = pygame.Surface(image.get_size(), pygame.SRCALPHA)
        colored.fill((*color, 255))
        colored.blit(image, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        return colored