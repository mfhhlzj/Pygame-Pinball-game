

import pygame
import random


df=[0,0]#得分
rungging = False#控制游戏开关
numbers = [[ 3, -3, 2, -2, 4, -4],list(range(100, 600, 20))]#生成随机数的列表0是速度1是坐标
sd = [random.choice(numbers[0]), random.choice(numbers[0])]#速度随机数


pygame.init()
circle_spd = pygame.Vector2(sd)
screen=pygame.display.set_mode((1800, 800))
circle_rad = 20
circle_pos = pygame.Vector2(750, 350)
clock = pygame.time.Clock()
square_pos = [pygame.Rect(960, 760,  225, 25), pygame.Rect(960, 40,  225, 25)]



while True :

    font = pygame.font.Font(r"C:\Windows\Fonts\simhei.ttf", 60)
    text = "单人按1 双人按2"
    text_surface = font.render(text, True, (25, 200, 255))
    screen.blit(text_surface, (800,200))

    keys = pygame.key.get_pressed()

    if keys[pygame.K_1]:
        wj = 1 #玩家数量
        rungging = True
    if keys[pygame.K_2]:
        wj = 2
        rungging = True
    if rungging:

        if sd[0] > 10:
            sd[0] = 10
        elif sd[0] < -10 :
            sd[0] = -10
        elif sd[1] < -10 :
            sd[1] = -10
        elif sd[1] > 10:
            sd[1] = 10
        if keys[pygame.K_LEFT] and square_pos[0].x > 5:
            square_pos[0].x -= 10
        if keys[pygame.K_RIGHT] and square_pos[0].x < 1580:
            square_pos[0].x += 10
        if keys[pygame.K_a] and square_pos[1].x > 5 and wj == 2:
            square_pos[1].x -= 10
        if keys[pygame.K_d] and square_pos[1].x < 1580 and wj == 2:
            square_pos[1].x += 10

        if circle_pos[0] < circle_rad:
            circle_pos.update(circle_rad, circle_pos[1])
            circle_spd.update(-circle_spd[0], circle_spd[1])
        elif circle_pos[0] > screen.get_width() - circle_rad:
            circle_pos.update(screen.get_width() - circle_rad, circle_pos[1])
            circle_spd.update(-circle_spd[0], circle_spd[1])
        elif circle_pos[1] < 0:
            circle_pos.update(circle_pos[0], circle_rad)
            circle_spd.update(circle_spd[0], -circle_spd[1])
        elif circle_pos[1] < 60 and wj == 2:
            if (circle_pos.y - circle_rad <= square_pos[1].bottom and
               circle_spd.y < 0 and
               circle_pos.x >= square_pos[1][0].left - circle_rad and
                   circle_pos.x <= square_pos[1][0].right + circle_rad):
                circle_pos.y = square_pos[1][0][1]+circle_rad
                circle_spd.y = -circle_spd.y * 1.5
                circle_spd.x = circle_spd.x * 1.2
            else:
                circle_pos = pygame.Vector2(random.choice(numbers[1]), random.choice(numbers[1]))
                df[0] += 1
                circle_spd.update(sd)        
        elif circle_pos[1] > 750:
            if (circle_pos.y + circle_rad >= square_pos[0].y and
                circle_pos.y + circle_rad <= square_pos[0].y + square_pos[0].height and
                circle_pos.x >= square_pos[0].x and
                    circle_pos.x <= square_pos[0].x + square_pos[0].width):
                circle_pos.y = square_pos[0].y - circle_rad
                circle_spd.y = -circle_spd.y * 1.5
                circle_spd.x = circle_spd.x * 1.2
                if wj != 2:
                    df[0] += 1
            else:
                circle_pos = pygame.Vector2(random.choice(numbers[1]), random.choice(numbers[1]))
                if wj != 2:
                    df[1] -= 1
                else :
                    df[1] += 1    
                circle_spd.update(sd)
        if circle_pos[1] > 740 and circle_spd[1] > 3 :
            circle_pos[1] += 3
        elif circle_pos[1] < 60 and circle_spd[1] < -3:
            circle_pos[1] -= 3
        else:
            circle_pos = circle_pos + circle_spd
        

        pygame.draw.rect(screen, (255, 9, 9), square_pos[0])
        pygame.draw.circle(screen, (255, 255, 9), (int(
            circle_pos.x), int(circle_pos.y)), circle_rad)
        if wj ==2 :
            pygame.draw.rect(screen, (9, 9, 255), square_pos[1])


        font = pygame.font.Font(r"C:\Windows\Fonts\simhei.ttf", 36)
        if wj ==1:
            text = f"得分: {df}"
            text_surface = font.render(text, True, (255, 255, 255))
            screen.blit(text_surface, (10, 10))
        else:
            text = f"1得分: {df}"
            text_surface = font.render(text, True, (255, 255, 255))
            screen.blit(text_surface, (10, 10))
            text1 = f"2得分: {df1}"
            text_surface1 = font.render(text1, True, (255, 255, 255))
            screen.blit(text_surface1, (10, 40))


        screen.fill((0, 0, 0))
        if keys[pygame.K_ESCAPE] :
            break
        if pygame.event.get(pygame.QUIT):
            break

    if keys[pygame.K_ESCAPE]:
        break
    if pygame.event.get(pygame.QUIT):
        break

    pygame.display.flip()
    clock.tick(60)
pygame.quit()
if wj ==1:
    print("最终得分"+str(df))
else :
    print("最终得分 1:"+str(df)+" 2:"+str(df1))
