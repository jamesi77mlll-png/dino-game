import pygame as pg

pg.init()
screen=pg.display.set_mode((800,300))
pg.display.set_caption("小恐龙：初版！！！")

#恐龙数值
GROUND_LINE=250#地面高度
GRAVITY=1#重力
JUMP_SPEED=-15#起跳速度

#恐龙外形：
HEAD_Y=200#恐龙头顶所在的轴
DINO_X=80#恐龙最左侧所在的的x轴
DINO_W=40#Width恐龙宽度
DINO_H=50#Heigh恐龙身高

#障碍物：仙人掌的外形
CACTUS_W=20
CACTUS_H=40
CACTUS_START_X=820

#仙人掌数值
CACTUS_SPEED=5

#字体
font=pg.font.SysFont("arial",36)

#GAME OVER
def gameover_img():
    surf=font.render("GAME OVER!!",True,(200,40,40))
    screen.blit(surf,(310,110))

dino_y=HEAD_Y
dino_v=0
cactus_x=CACTUS_START_X
score=0
score_tick=0
game_over=False
clock=pg.time.Clock()

#初始化操作
def restart():
    global dino_y, dino_v, cactus_x, game_over,score,score_tick
    dino_y=HEAD_Y
    dino_v=0
    cactus_x=CACTUS_START_X
    score=0
    score_tick=0
    game_over=False
    

running=True


while running:
    for event in pg.event.get():
        if event.type==pg.QUIT:
            running=False
            
        #使用空格键让恐龙起跳 
        if event.type==pg.KEYDOWN and event.key==pg.K_SPACE: #空格键起跳
            if game_over:
                restart()
            else:
                if dino_y>=HEAD_Y: #检测能不能跳，防止二段跳
                    dino_v=JUMP_SPEED#速度赋值
                
    if not game_over:

        #分数
        score_tick=score_tick+1
        if score_tick>=60:
            score_tick=0
            score=score+1
        
        #恐龙运动            
        dino_y=dino_y+dino_v
        dino_v=dino_v+GRAVITY
        if dino_y>=HEAD_Y:
            dino_y=HEAD_Y
            dino_v=0
        #仙人掌运动
        cactus_x=cactus_x-CACTUS_SPEED
        if cactus_x<-CACTUS_W-1:#数值溢出一点点保证不出问题
            cactus_x=CACTUS_START_X#仙人掌飞回初始位置

        #碰撞检测
        dino_rect=pg.Rect(DINO_X,dino_y,DINO_W,DINO_H)
        cactus_rect=pg.Rect(cactus_x,GROUND_LINE-CACTUS_H,CACTUS_W,CACTUS_H)
        if dino_rect.colliderect(cactus_rect):
            game_over=True

    #恐龙颜色
    if game_over:
        dino_color=(200,40,40)
    else:
        dino_color=(40,40,40)
            
        

    screen.fill((255,255,255))
    pg.draw.line(screen,(80,80,80),(0,GROUND_LINE),(800,GROUND_LINE),3)#地面
    pg.draw.rect(screen,dino_color,(DINO_X,dino_y,DINO_W,DINO_H))#简易恐龙替代：长方形
    pg.draw.rect(screen,(90,140,90),(cactus_x,GROUND_LINE-CACTUS_H,CACTUS_W,CACTUS_H))#绘制仙人掌

    #分数显示
    txt=font.render("score:  "+str(score),True,(80,80,80))
    screen.blit(txt,(10,10))

    #GAME OVER 绘制
    if game_over:
        gameover_img()
    
    pg.display.update()

    clock.tick(60)
    
pg.quit()
                 

                            
                            


