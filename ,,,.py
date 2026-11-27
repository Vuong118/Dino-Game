import pygame
pygame.init()
clock=pygame.time.Clock()

pygame.display.set_caption('Dino game')
icon=pygame.image.load(r'assets\dinosaur.png')

screen=pygame.display.set_mode((600,300))

bg=pygame.image.load(r'assets\background.jpg')
tree=pygame.image.load(r'assets\tree.png')
tree2=pygame.image.load(r'assets\tree.png')
dino=pygame.image.load(r'assets\dinosaur.png')

sound1=pygame.mixer.Sound(r'sound\tick.wav')
sound2=pygame.mixer.Sound(r'sound\te.wav')

score,hscore=0,0
bg_x,bg_y=0,0
tree_x,tree_y=550,230
tree2_x,tree2_y=350,230
dino_x,dino_y=0,230
x_def=5 
y_def=7 #dino
jump=False
gameplay=True

def checkvc():
    if dino_hcn.colliderect(tree_hcn):
        pygame.mixer.Sound.play(sound2) 
        return False
        
    return True

game_font=pygame.font.Font('diem.TTF',20)
def score_view():
    if gameplay:
        score_txt=game_font.render(f'Score: {int(score)}',True,(255,0,0))   
        screen.blit(score_txt,(250,50)) 
        hscore_txt=game_font.render(f'High Score: {int(hscore)}',True,(255,0,0))   
        screen.blit(hscore_txt,(350,50)) #chỉnh vị trí chữ
    else:
        score_txt=game_font.render(f'Score: {int(score)}',True,(255,0,0))
        screen.blit(score_txt,(250,50)) 
        hscore_txt=game_font.render(f'High Score: {int(hscore)}',True,(255,0,0))   
        screen.blit(hscore_txt,(350,50)) 
        over_txt=game_font.render(f'Game Over: {int(hscore)}',True,(255,0,0))   
        screen.blit(over_txt,(250,200)) 
#Vòng lặp xử lý game
running=True
while running:
    
    clock.tick(60)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_SPACE and gameplay:
                if dino_y==230:
                    jump=True
                    pygame.mixer.Sound.play(sound1) #Âm thanh khi nhảy
            if event.key==pygame.K_SPACE and gameplay==False:
                gameplay=True
    
    if gameplay:
        #bg
        bg_hcn=screen.blit(bg,(bg_x,bg_y))
        bg2_hcn=screen.blit(bg,(bg_x+600,bg_y))
        bg_x-=x_def
        if bg_x==-600: bg_x=0
        #tree
        tree_hcn=screen.blit(tree,(tree_x,tree_y))
        tree_x-=x_def
        if tree_x==-20: tree_x=600  #Chỉnh vị trí của cây

        tree2_hcn=screen.blit(tree2,(tree2_x,tree2_y))
        tree2_x-=x_def
        if tree2_x==-20: tree2_x=600  #Chỉnh vị trí của cây

        #dino
        dino_hcn=screen.blit(dino,(dino_x,dino_y))
        if dino_y>=80 and jump:
            dino_y-=y_def
        else:
            jump=False
        if dino_y<230 and jump==False:
            dino_y+=y_def
        score+=0.01 #chỉnh tăng số điểm
        if hscore<score: hscore=score
        gameplay=checkvc()
        score_view()
    else:
        #Reset game
        bg_x,bg_y=0,0
        tree_x,tree_y=550,230
        dino_x,dino_y=0,230
        bg_hcn=screen.blit(bg,(bg_x,bg_y))
        tree_hcn=screen.blit(tree,(tree_x,tree_y))
        tree2_hcn=screen.blit(tree,(tree_x,tree_y))
        dino_hcn=screen.blit(dino,(dino_x,dino_y))
        score=0
        score_view()
    pygame.display.update()
