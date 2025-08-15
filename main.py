import pygame, sys, random, json

def get_save_data():
    try:
        with open('save.json', 'r') as save_file:
            content = save_file.read()
            if not content.strip():  # If file is empty
                return {"record": 0}
            return json.loads(content)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"record": 0}

def set_save_data(new_record):
    try:
        with open("save.json", "w") as save_file:
            data_to_save={
                "record":new_record
            }
            json.dump(data_to_save, save_file, ensure_ascii=False, indent=4)
    except FileNotFoundError:
        print("Файл не найден!")

# def save_game_status():
#     data = {
#         "plr": {
#             "head": [plr.head.x, plr.head.y],
#             "head_dir":[],
#             "body": [[plr.body.x, plr.body.y],[plr.body.x, plr.body.y]]
#         },
#         "food": [[x, y][x, y]]
#     }
UP="UP"
DOWN="DOWN"
LEFT="LEFT"
RIGHT="RIGHT"
width = 1500
height = 900
score = 0
record=get_save_data()
size= 20
# max_score = (width // size) * (height // size)
pygame.init()
score_font = pygame.font.Font("Raleway-Regular.ttf", 24)
record_font = pygame.font.Font("Raleway-Regular.ttf", 24)
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Змейка")
clock=pygame.time.Clock()
fps=5
pygame.display.flip()
foodcolor=(255, 0, 0)
food= 0
pause = False


class Snake():
    def __init__(self, size = 20) -> None:
        self.headcolor=(255, 0, 0)
        self.bodycolor=(0, 255, 0)
        
        self.head=  pygame.Rect(400, 260, size, size)
        self.head_dir= "UP"
        self.speed = size
        self.size = size
        self.body = [
            {
                "segment":   pygame.Rect(400, 260, size, size),
                "dir":"UP"
            }, 
            {
                "segment":   pygame.Rect(400, 280, size, size),
                "dir":"UP"
            },
            {
                "segment":   pygame.Rect(400, 300, size, size),
                "dir":"UP"
            },
        ]
    def draw(self):
        for i in self.body:
            pygame.draw.rect(screen, self.bodycolor,  i["segment"] )
        pygame.draw.rect(screen, self.headcolor, self.head)
    def move(self):
        lastx= self.head.x 
        lasty= self.head.y
        lastdir=self.head_dir

        if self.head_dir== "UP":
            self.head.y-=self.speed
        if self.head_dir== "DOWN":
            self.head.y+=self.speed
        if self.head_dir== "LEFT":
            self.head.x-=self.speed
        if self.head_dir== "RIGHT":
            self.head.x+=self.speed
        if self.head.x>=width:
            self.head.x = 0 
        if self.head.y>=height:
            self.head.y = 0
        if self.head.x < 0:
            self.head.x = width -20
        if self.head.y < 0:
            self.head.y = height -20 
        for i in self.body:
            segmentx=i["segment"].x
            segmenty=i["segment"].y
            segmentdir=i["dir"]
            i["segment"].x=lastx
            i["segment"].y=lasty
            i["dir"]=lastdir
            lastx=segmentx
            lasty=segmenty
            lastdir=segmentdir
plr= Snake()

foods=[]
def spawnfood(c = 1):
    for i in range (c):
        food=pygame.Rect((random.randint(0, width)//size)*size, (random.randint(0, height)//size)*size, size, size)
        foods.append(food)

spawnfood(40)



button_width = 200
button_height = 50

play_button_x = width //  button_width 
play_button_y = height // 2 - button_height // 2 - 50

exit_button_x = width // button_width
exit_button_y = height // 2 - button_height // 2 + 50

size_window_x = width // button_width
size_window_y = height // 2 - button_height // 2 - 150

button_color = (255, 255, 255)
button_text_color = (0, 0, 0)

running = True
game_started = False
def exit():
        pygame.quit()
        sys.exit()

while running:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE and game_started:
            pause =not pause
            # if pause:
                # save_game_status()    
        if event.type == pygame.MOUSEBUTTONDOWN:
            if play_button_x <= event.pos[0] <= play_button_x + button_width and \
               play_button_y <= event.pos[1] <= play_button_y + button_height:
                game_started = True
            if (exit_button_x <= event.pos[0] <= exit_button_x + button_width and \
               exit_button_y <= event.pos[1] <= exit_button_y + button_height) or event.type == pygame.QUIT:
                exit()

    if not game_started:
        screen.fill((0, 0, 0))

        play_button = pygame.Rect(play_button_x, play_button_y, button_width, button_height)
        pygame.draw.rect(screen, button_color, play_button)
        play_text = score_font.render("Play", True, button_text_color)
        screen.blit(play_text, (play_button_x + button_width // 2 - play_text.get_width() // 2,
                                play_button_y + button_height // 2 - play_text.get_height() // 2))
        
        exit_button = pygame.Rect(exit_button_x, exit_button_y, button_width, button_height)
        pygame.draw.rect(screen, button_color, exit_button)
        exit_text = score_font.render("Exit", True, button_text_color)
        screen.blit(exit_text, (exit_button_x + button_width // 2 - exit_text.get_width() // 2,
                                exit_button_y + button_height // 2 - exit_text.get_height() // 2))
        
        size_window = pygame.Rect(size_window_x, size_window_y, button_width, button_height)
        pygame.draw.rect(screen, button_color, size_window)
        size_window_text = score_font.render("resolution", True, button_text_color)
        screen.blit(size_window_text, (size_window_x + button_width // 2 - size_window_text.get_width() // 2,
                                size_window_y + button_height // 2 - size_window_text.get_height() // 2))
        pygame.display.update()
    else:
        for event in events:
            if pause:
                break
            if event.type == pygame.QUIT:
                exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_s and plr.head_dir != "UP":
                plr.head_dir= "DOWN"
            if event.type == pygame.KEYDOWN and event.key == pygame.K_w and plr.head_dir != "DOWN":
                plr.head_dir= "UP"
            if event.type == pygame.KEYDOWN and event.key == pygame.K_d and plr.head_dir != "LEFT":
               plr.head_dir= "RIGHT"
            if event.type == pygame.KEYDOWN and event.key == pygame.K_a and plr.head_dir != "RIGHT":
                plr.head_dir= "LEFT"
        if not pause:
            plr.move()
            foodtodel= -1
            for i in range(len(foods)):
                if plr.head.colliderect(foods[i]):
                    score+=1
                    foodtodel= i
                    newsegment= {
                        "segment":   pygame.Rect(1, 1, size, size),
                        "dir":"UP"
                    }
                    if plr.body[-1]["dir"]==UP:
                        newsegment["segment"].x=plr.body[-1]["segment"].x
                        newsegment["segment"].y=plr.body[-1]["segment"].y+size
                    if plr.body[-1]["dir"]==DOWN:
                        newsegment["segment"].x=plr.body[-1]["segment"].x
                        newsegment["segment"].y=plr.body[-1]["segment"].y-size
                    if plr.body[-1]["dir"]==LEFT:
                        newsegment["segment"].x=plr.body[-1]["segment"].x+size
                        newsegment["segment"].y=plr.body[-1]["segment"].y
                    if plr.body[-1]["dir"]==RIGHT:
                        newsegment["segment"].x=plr.body[-1]["segment"].x-size
                        newsegment["segment"].y=plr.body[-1]["segment"].y
                    plr.body.append(newsegment)
            if foodtodel!= -1:
                while  foods[foodtodel].colliderect(plr.head) or foods[foodtodel].collidelist(list(map(lambda n: n["segment"], plr.body))) != -1 :
                    foods[foodtodel].x=(random.randint(0, width)//size)*size
                    foods[foodtodel].y=(random.randint(0, height)//size)*size
                    # for i in body:
                    #     if not i["segment"].colliderect(foods[foodtodel]):
                    #         break

            for i in plr.body:
                if i["segment"].colliderect(plr.head):
                    scount=len(plr.body)
                    scount -=3
                    for i in range(scount):
                        plr.body.pop()
                    last_record=get_save_data()
                    if score > last_record:
                        set_save_data(score)
                        record=score
                    score= 0

        screen.fill((0,0,0))
        plr.draw()
        for i in foods:
            pygame.draw.rect(screen, foodcolor, i)
        show_score = score_font.render("score: " + str(score), 1, (255, 255, 255))
        show_record = record_font.render("record: " + str(record), 1, (255, 255, 255))
        screen.blit(show_score, (400, 20))
        screen.blit(show_record, (400, 40))
        clock.tick(fps)
        pygame.display.update()

pygame.quit()
sys.exit()