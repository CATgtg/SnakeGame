import snake
import pygame

pygame.init()  # pygameを初期化
screen = pygame.display.set_mode((snake.WINDOW_WIDTH, snake.WINDOW_HEIGHT ))  # ウィンドウサイズ指定
pygame.display.set_caption("Snake Game")  # タイトル

square_num = 10
square_size = snake.WINDOW_WIDTH//square_num
crossedPoint = []

# ステージ背景の描写
def drawGrid():
    for i in range(square_num):
        pygame.draw.line(screen, (255,255,255), (0,i*square_size), (snake.WINDOW_WIDTH,i*square_size), 3)
        pygame.draw.line(screen, (255,255,255), (i*square_size,0), (i*square_size,snake.WINDOW_HEIGHT), 3)

for i in range(square_num):
        for j in range(square_num):
            crossedPoint.append([i*square_size,j*square_size])


object = snake.Snake()
subs = []

clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # ウィンドウの×ボタンで終了
            running = False
    object.handleKeys()
    if(object.position in crossedPoint):
        if(len(subs) < object.length):
            if(len(subs) == 0):
                subs.append(snake.Snake(object.currentPositionX()+square_size*(object.direction[0]/-4)*len(subs), object.currentPositionY()+square_size*(object.direction[1]/-4)*len(subs)))
            else:
                subs.append(snake.Snake(subs[len(subs)-1].currentPositionX()+square_size*(subs[len(subs)-1].direction[0]/-4), subs[len(subs)-1].currentPositionY()+square_size*(subs[len(subs)-1].direction[1]/-4)*len(subs)))
        object.direction = object.nextDirection
        subs[0].nextDirection = object.direction
    for i in range(len(subs)):
        if(subs[i].position in crossedPoint): # ケツ用
            subs[i].direction = subs[i].nextDirection
            if(i == 0):
                subs[i].nextDirection = object.direction
            else:
                subs[i].nextDirection = subs[i-1].direction
    object.move()
    for i in subs: # ケツ用
        i.move()
    screen.fill((0, 0, 128))
    drawGrid() # 背景の格子を描写
    if(object.position[0]+square_size > snake.WINDOW_WIDTH or
                object.position[1]+square_size > snake.WINDOW_HEIGHT or 
                object.position[0] < 0 or 
                object.position[1] < 0):
        object.direction = snake.death #移動方向を0,0(=無)に変更して停止 => ゲームオーバー
        font = pygame.font.Font(None, 55)
        gameover = True
        while gameover:
            screen.fill((0, 0, 0)) 
            text = font.render("Game Over", True, (255, 255, 255))
            text2 = font.render("Press R to RESTART", True, (255, 255, 255))
            text_rect = text.get_rect(center=(snake.WINDOW_WIDTH//2, snake.WINDOW_HEIGHT//2 - font.get_linesize()))
            text2_rect = text2.get_rect(center=(snake.WINDOW_WIDTH//2, snake.WINDOW_HEIGHT//2 + font.get_linesize()))
            screen.blit(text, text_rect)
            screen.blit(text2,text2_rect)
            for event in pygame.event.get():
                    if event.type == pygame.QUIT:  # ウィンドウの×ボタンで終了
                        gameover = False
                        running = False
                    elif event.type == pygame.KEYDOWN: #Rキーでゲームリセットのつもり
                        if event.key == pygame.K_r:
                            gameover = False
                            object.RESET()  #キューブの状態初期化
                            subs.clear()
            pygame.display.flip()  # 画面更新
            clock.tick(60) # FPS
    pygame.draw.rect(screen, (255,255,255), (object.position[0],object.position[1],square_size,square_size)) #(positionX,positionY,width,height)
    for i in subs:# ケツ用
        pygame.draw.rect(screen, (255,255,255), (i.position[0],i.position[1],square_size,square_size))
    pygame.display.flip()  # 画面更新
    clock.tick(60) # FPS

pygame.quit()
