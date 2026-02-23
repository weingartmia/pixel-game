import pygame,pygame_textinput
import numpy as np
import random as r
import my_widgets
import  generate
import sys
import importlib.resources as resources



pygame.init()


class Colors:

    class Button:

        hover_color_over=(50,50,20)
        color_over=(20,20,20)
        border_color_over=(5,5,5)

        hover_color_default=(250,250,250)
        color_default=(0,0,0)
        border_color_default=(20,20,20)

        color_setting=(10,10,10)

    class Screen:

        game_over= (10,10,10)
        finish_screen=(10,10,10)
        intro=(10,10,10)

    class Label:

        color_default=(0,0,0)
        border_color_default=(60,70,200)

class PauseScreen():

    def __init__(self):

        self.screen=pygame.display.set_mode((500,500))
        self.screen.fill(Colors.Screen.finish_screen)

        self.button=my_widgets.Button(surface=self.screen,callback=self.call_intro, text="Return to main screen",color=Colors.Button.color_default,hover_color=Colors.Button.hover_color_default,border_color=Colors.Button.border_color_default,heigh=50,width=250,x=100,y=200)
        self.title_label=my_widgets.Label(surface= self.screen,text="Pause",color=Colors.Label.color_default,border_color=Colors.Label.border_color_default,x=0,y=0,heigh=100,width=500)
        self.running=True
        print("finish")
        self.main_loop()
    
    def main_loop(self):

        while self.running:

            for event in pygame.event.get():

                self.button.handle_event(event)

                if event.type == pygame.QUIT:
                    self.running=False

            self.title_label.draw()
            self.button.draw()

            pygame.display.flip()

    def call_intro(self):
        # Intro()
        self.running=False


class GameOver():
    
        def __init__(self):        

            self.screen=pygame.display.set_mode((500,500))
            self.screen.fill(Colors.Screen.game_over) 
            self.button=my_widgets.Button(surface=self.screen,text="Retry",callback=self.call_game,hover_color=Colors.Button.hover_color_over,color=Colors.Button.color_over,border_color=Colors.Button.border_color_over,x=110,y=200,heigh=50,width=250) 
            self.return_button=my_widgets.Button(surface=self.screen,text="Return to main screen",callback=self.call_intro,hover_color=Colors.Button.hover_color_over,color=Colors.Button.color_over,border_color=Colors.Button.border_color_over,x=110,y=300,heigh=50,width=250) 
            self.title_label=my_widgets.Label(surface= self.screen,text="Game Over",color=Colors.Label.color_default,border_color=Colors.Label.border_color_default,x=0,y=0,heigh=100,width=500)
            self.running=True

            self.main_loop()
        
        def main_loop(self):



            while self.running:

                for event in pygame.event.get():

                    self.button.handle_event(event)
                    self.return_button.handle_event(event)

                    if event.type== pygame.QUIT:
                        running =False

                self.return_button.draw()
                self.button.draw()
                self.title_label.draw()
                pygame.display.flip()

        def call_game(self):
            
            Settings.pack=Settings.current_diff[:]
            MainGame(Settings.pack)
            self.running=False

        def call_intro(self):

            Intro()
            self.running=False



class MainGame:

    def __init__(self,pack:dict):
        

        self.Time=pygame.time.Clock()

        self.screen= pygame.display.set_mode((500,500))

        self.arr= generate.make_array(5,5)

        pygame.display.set_caption(("Maze"))

        self.player_image=pygame.image.load("player.PNG").convert_alpha()
        self.back_flower_mage=pygame.image.load("back_grass.png").convert_alpha()
        self.back_dirt_mage=pygame.image.load("back_dirt.png").convert_alpha()

        images={"0.png","1.png","2.png","3.png","4.png","6.png","15.png","7.png","8.png","9.png","10.png","11.png","12.png","13.png","14.png","22.png","23.png","24.png"}
        player_images_raw={"16.png","17.png","18.png","19.png"}
        hearts_images_raw={"20.png","21.png"}
        random_char_raw={"25.png"}

        self.pygame_images={}
        self.player_images={}
        self.hearts_images={}
        self.random_rect_images={}

        self._read_files(images,self.pygame_images)
        self._read_files(player_images_raw,self.player_images)
        self._read_files(hearts_images_raw,self.hearts_images)
        self._read_files(random_char_raw,self.random_rect_images)

        self.player=my_widgets.Player_char(size_x=500,size_y=500,screen=self.screen,tail=True)
        self.random_rect= my_widgets.Random_char(size_x=500,size_y=500,color=(50,170,100),x=250,y=250,w=70,h=70)

        self.time_period=pack['time_period']
        self.target_step= pack['default_step']
        self.lowered_step=pack['lowered_step']
        self.step=self.target_step

        # self.heart_index=0
        self.counter=2000
        self.step_counter=500
        self.new_last_element=0
        self.enclosing_show=True
        self.countdown=0
        self.start_timer=True
        self.true_time_period_index=0

        self.on_cell= pygame.USEREVENT +1
        self.off_cell=pygame.USEREVENT +2
        self.tale_collision=pygame.USEREVENT +3
        self.random_collision =pygame.USEREVENT +4
        self.draw_enclosing=pygame.USEREVENT +5
        self.delete_rect_tale= pygame.USEREVENT +6

        pygame.time.set_timer(self.delete_rect_tale,self.time_period)

        self._main_loop()

    def _read_files(self,images,dict):

       
        for i,name in enumerate(images):
            try:
        # Open the resource file from the package
                with resources.files("resources").joinpath(name).open("r", encoding="utf-8") as f:
 
                    dict[int(name.replace(".png",""))]=pygame.image.load(f).convert_alpha()
                    sys.exit()
            except Exception as e:
                print(f"Error: config.json not found in package resources. {e}")
                sys.exit(1)
        
    
 #vital methods

    def _main_loop(self):

        self.running =True

        while self.running:

            gray=(20,30,40)
            white=(200,230,240)

            # cl={0:gray,1:white}
            # il={0:self.back_flower_mage,1:self.back_dirt_mage}

            self.numpy_array=my_widgets.Numpy_screen(array=self.arr,screen=self.screen, size_x=500,size_y=500,image_labels=self.pygame_images)
            # self.player._drawing()
            self.random_rect.create_position(self.screen,self.step)

            for event in pygame.event.get():
                
                self.event_handling(event)

                
            self.method_call()
            pygame.display.flip()
            self.Time.tick(150)

    def event_handling(self,event): #checking each event in loop

        if event.type==pygame.QUIT:

            self.running=False

        if event.type==pygame.KEYDOWN:

            self.pause_screen_check()
            self.player.move(plus_x_image=self.player_images[18],minus_x_image=self.player_images[19],plus_y_image=self.player_images[16],minus_y_image=self.player_images[17])
           
        if event.type ==self.on_cell:

            self.player._drawing((100,100,10))

        if event.type==self.off_cell:

            # print(self.step)
            self.player._drawing((10,170,10))

        if event.type==self.tale_collision:
            
            self.step=self.lowered_step

        if event.type ==self.random_collision:

            self.hearts_handling()

        if event.type == self.draw_enclosing:

            self.enclosing_blink()

        if event.type == self.delete_rect_tale:

            self.player_pop_first()

    def method_call(self): # method for calling other methods


        self.make_players_rects()
        self.hearts_drawing()
        self.cell_handling()
        self.player_collision()
        self.player_checking()

        if self.step==self.lowered_step:

            self.step_increasing()  


# mainly players methods

    def make_players_rects(self): #update current player and make valid rect tale list 

        self.current_player:pygame.Rect = self.player.players_rect[-1]
        # self.screen.blit(self.image,self.current_player)

        self.player_rects=self.player.players_rect[:]
        if len(self.player_rects)>0:
            self.player_rects.pop(-1)

    def player_random_rects_check(self): #check if playeyr and random rect are in collision


        if self.current_player.colliderect(self.random_rect.rect):

            

            pygame.event.post(pygame.event.Event(self.random_collision))

    def player_collision(self): # checking collision between players tale and random rect, get index and remove from tale
      
        # index= self.random_rect.rect.collidelistall(self.player_rects)
        collision,index=self.collidelistall_check(self.player_rects,self.random_rect.rect)

        if collision:
            
            
            pygame.event.post(pygame.event.Event(self.tale_collision))

            true_index=self.get_index(self.player.players_info[2],self.random_rect.rect)

            
            self.pop_index(index,self.player.players_info[0])
            self.make_index_none(true_index,self.player.players_info[1])
            self.make_index_none(true_index,self.player.players_info[2])

    def player_checking(self):# check if player is colliding with their tale and get index of the rect

        # index_tale=self.current_player.collidelist(self.player_rects)
        collision,index=self.collidelistall_check(self.player_rects,self.current_player)

        if collision:

            trrue_rects_list=self.player.players_info[2]
            lenght= len(trrue_rects_list)

            list_index=self.get_index(self.player.players_info[2],self.current_player)
            true_index=list_index[0]

            valid_rects = trrue_rects_list[true_index:lenght+1]

            self.containing_check(valid_rects)
            valid_rects.clear()
    
    def player_pop_first(self):# pop first rect in tale 
        
        if len(self.player.players_info[0])>1:
                
                if self.player.players_info[2][self.true_time_period_index]!=None:
                    
                    #self.player_rects.pop()
                    self.player.players_info[0].pop(0)

                    self.player.players_info[1][self.true_time_period_index]=None
                    self.player.players_info[2][self.true_time_period_index]=None

                self.true_time_period_index+=1


# cell and player methods

    def cell_handling(self):# changing color of tale and player dependening on current position


        cell_info= self.numpy_array.cells_info

        cells= self.numpy_array.cells_rects
         
        index= self.current_player.collidelist(cells)

        if cell_info[index] == 6:

            pygame.event.post(pygame.event.Event(self.on_cell))

        elif cell_info[index]!=6:

            pygame.event.post(pygame.event.Event(self.off_cell))
            self.player_random_rects_check()  

# hearts methods

    def hearts_handling(self): # after collision with random rect, heart changes color, if there isnt any heart left game over
        
            pygame.time.set_timer()
            if self.counter>200:
                        
                # self.hearts[self.heart_index][1]=(100,100,100)
                Settings.pack["hearts"][Settings.pack["heart_index"]][1]=(100,100,100)
                Settings.pack["heart_index"]+=1
        
                self.counter=0
                print(Settings.pack["heart_index"])
                

            if Settings.pack["heart_index"]>2:
                
                self.get_from_main_game(callback=GameOver)
                self.counter=0

    def hearts_drawing(self): # draw heart depending on their state

        hearts=Settings.pack["hearts"]
        for heart in hearts:
            
            color=heart[1]
            heart_rect=heart[0]
            # pygame.draw.rect(self.screen,color,heart_rect)
            if color==(100,100,100):
                self.screen.blit(self.hearts_images[21],heart_rect)
            else:
                self.screen.blit(self.hearts_images[20],heart_rect)

# step methods

    def step_increasing(self):# if step is lowered, coundown will begin and arter certain amount of time step will get back to default


        self.step_counter+=1

        if self.step_counter>10000:

            self.step=self.target_step
            self.step_counter=0


# handling index methods and lists

    def pop_index(self,index:list,target_list:list):#pop index,that is also list in target_list
            
            index=index[::-1]

            for i in index:


                target_list.pop(i)

    def make_index_none(self,index:list,target_list:list):# make None at specified index list

            
            for i in index:

                target_list[i]=None

    def get_index(self,list_of_values:list,target_rect:pygame.Rect) -> list: #get index from list after collidelist
        index_tale=[]
        for index, rect in enumerate(list_of_values):

            if rect==None:
                pass
            elif target_rect.colliderect(rect):
                index_tale.append(index)
                # print(f"{self.current_player}  {tale_rect} {index} {index_tale}")

        
        return index_tale

    def collidelistall_check(self,list,rect : pygame.Rect):#check if arg list and arg rect is in collision

        index= rect.collidelistall(list)

        if len(index)==0:
            return False,index
        else:
            return True,index

# mainly enclosing methods
        
    def containing_check(self,valid_rects):# check if there is any deleted rect in players true rect if no enclosing is called

        x_values=np.array([])
        y_values=np.array([])
        skip=False

        for i, single_rect in enumerate(valid_rects):
            

            if single_rect!=None:# rect in tale isnt deleted

                single_rect : pygame.Rect
                x= single_rect.x
                y=single_rect.y
                x_values= np.append(x_values,x)
                y_values=np.append(y_values,y)

            else:#is deleted,break
                print("break")
                skip = True
                break

        if not skip:# in the end enclosing is created
            self.make_enclosing(x_values,y_values)
    
    def get_enclosing_values(self,x_values,y_values) : # return enclosing width, height,min_x and min y

            max_x=np.max(x_values)# get rect with biggets x coordinate(rest is the same)
            min_x = np.min(x_values)
        

            max_y= np.max(y_values)
            min_y=np.min(y_values)

            width=max_x-min_x # width and height is difference of smallets and biggets position of x and y
            height= max_y-min_y
            enclosing_values=[width,height,min_x,min_y]


            return enclosing_values

    def make_enclosing(self,x_values,y_values):# make object enclosing from returned values and check if it contains random rect  

            enclosing_values=self.get_enclosing_values(x_values,y_values)

            width=enclosing_values[0]
            height=enclosing_values[1]
            min_x=enclosing_values[2]
            min_y=enclosing_values[3]

            if self.start_timer:
                pygame.time.set_timer(self.draw_enclosing,100)
                self.start_timer=False

            # enclosing=pygame.Rect(player_x,player_y,width,heigh)

            self.enclosing= pygame.Rect(min_x,min_y,width,height)

            if self.enclosing_show and self.enclosing.contains(self.random_rect.rect) :
                
                pygame.draw.rect(self.screen,(50,100,70),self.enclosing)
            # pygame.time.delay(2000)

    def enclosing_check(self):# check if enclosing contains random rect for last time, if yes finish is called

        if self.enclosing.contains(self.random_rect.rect):

            print("over")
            self.get_from_main_game(MainGame,Settings.pack)

    def enclosing_blink(self):#decide if will enclosing show and if coundown is bigger then 15 final enclosing check willl be called

        self.enclosing_show= not self.enclosing_show
        self.countdown+=1
        print(f"countdown {self.countdown} show {self.enclosing_show}")

        if self.countdown>15:

                
            self.countdown=0
            self.enclosing_show=True
            pygame.time.set_timer(self.draw_enclosing,0)
            self.enclosing_check()


# getting from main game

    def get_from_main_game(self,callback,arg:dict=None): # clearing lists and data from last game and calling main game again

        self.clear_lists()
        if arg==None:
            callback()
        else:
            callback(arg)
 
        # self.running=False
           
    def clear_lists(self):# clear lists

        self.player.players_info[0].clear()
        self.player.players_info[1].clear()
        self.player.players_info[2].clear()
        self.player_rects.clear()

    def pause_screen_check(self):# check if exit is pressed,then called pause screen

        keys=pygame.key.get_pressed()


        if keys[pygame.K_ESCAPE]:

            PauseScreen()
        
    


class Intro():

    def __init__(self):
        screen = pygame.display.set_mode((500, 500))
        screen.fill(Colors.Screen.intro)
        pygame.display.set_caption("Intro")


        self.main_button=my_widgets.Button(surface=screen,hover_color=Colors.Button.hover_color_default,color=Colors.Button.color_default,text="Play",callback=self.call_game,x=160,y=200,width=150,heigh=30,font_color=Colors.Button.hover_color_default,font="Arial",font_size=15)
        self.setting_button=my_widgets.Button(surface=screen,hover_color=Colors.Button.hover_color_default,color=Colors.Button.color_default,text="Settings",callback=self.call_settings,x=160,y=250,width=150,heigh=30,font_color=Colors.Button.hover_color_default,font="Arial",font_size=15)
        self.label=my_widgets.Label(surface=screen,color=Colors.Button.color_default,text="Something that resembles game",x=0,y=0,width=500,heigh=100,font_size=40,font_color=Colors.Button.hover_color_default,font="Computer")
    

        self.running=True
        self.main_loop()

    def main_loop(self):
        while self.running:

            for event in pygame.event.get():

                self.main_button.handle_event(event)
                self.setting_button.handle_event(event)

                if event.type== pygame.QUIT:
                    self.running =False

            if not Settings.pack:
                Settings.pack={"default_step" : 0.4,"lowered_step" :0.2,"time_period":1500, "hearts":[[pygame.Rect(390,10,20,20),(250,0,0)],[pygame.Rect(430,10,20,20),(250,0,0)],[pygame.Rect(470,10,20,20),(250,0,0)]], "heart_index":0}

            self.label.draw()
            self.main_button.draw() 
            self.setting_button.draw()
            pygame.display.flip()

    def call_game(self):

        MainGame(Settings.pack)
        self.running=False

    def call_settings(self):

        Settings()
        self.running=False

class Settings():
    def __init__(self):
        self.screen = pygame.display.set_mode((500, 500))
        self.screen.fill(Colors.Screen.finish_screen)
        pygame.display.set_caption("Settings")

        self.label=my_widgets.Label(surface=self.screen,color=Colors.Button.color_setting,text="Difficulty",x=0,y=0,width=500,heigh=100,font_size=40,font_color=Colors.Button.hover_color_default,font="Computer")
        self.hard_button=my_widgets.Button(surface=self.screen,hover_color=Colors.Button.hover_color_default,color=Colors.Button.color_setting,text="Hard",callback=self.hard_game,x=160,y=100,width=150,heigh=30,font_color=Colors.Button.hover_color_default,font="Arial",font_size=20)
        self.hardcore_button=my_widgets.Button(surface=self.screen,hover_color=Colors.Button.hover_color_default,color=Colors.Button.color_setting,text="Hardcore",callback=self.hardcore_game,x=160,y=200,width=150,heigh=30,font_color=Colors.Button.hover_color_default,font="Arial",font_size=20)
        self.normal_button=my_widgets.Button(surface=self.screen,hover_color=Colors.Button.hover_color_default,color=Colors.Button.color_setting,text="Normal",callback=self.normal_game,x=160,y=300,width=150,heigh=30,font_color=Colors.Button.hover_color_default,font="Arial",font_size=20)

        self.running=True
        self.main_loop()

    pack={}
    current_diff={}

    def main_loop(self):
        while self.running:
            events=pygame.event.get()

            for event in events:

                self.hard_button.handle_event(event)
                self.hardcore_button.handle_event(event)
                self.normal_button.handle_event(event)

                if event.type== pygame.QUIT:
                    self.running =False

            self.label.draw()
            self.hard_button.draw()
            self.hardcore_button.draw()
            self.normal_button.draw()

            pygame.display.flip()
    
    def hard_game(self):

        
        self.current_diff={"default_step" : 0.4,"lowered_step" :0.2,"time_period":1500, "hearts":[[pygame.Rect(390,10,20,20),(250,0,0)],[pygame.Rect(430,10,20,20),(250,0,0)],[pygame.Rect(470,10,20,20),(250,0,0)]], "heart_index":0}
        self.pack=self.current_diff

        self.call_game()
        
    def hardcore_game(self):


        self.current_diff={"default_step" : 0.8,"lowered_step" :0.4,"time_period":1000,"hearts":[[pygame.Rect(390,10,20,20),(250,0,0)],[pygame.Rect(430,10,20,20),(250,0,0)],[pygame.Rect(470,10,20,20),(250,0,0)]],"heart_index":0}
        self.pack=self.current_diff

        self.call_game()

    def normal_game(self):


        self.current_diff={"default_step" : 1,"lowered_step" :0.6,"time_period":800,"hearts":[[pygame.Rect(390,10,20,20),(250,0,0)],[pygame.Rect(430,10,20,20),(250,0,0)],[pygame.Rect(470,10,20,20),(250,0,0)]],"heart_index":0}
        self.pack=self.current_diff

        self.call_game()

    def call_game(self):

        print(self.pack['time_period'])
        MainGame(self.pack)
        self.running=False



if __name__ =="__main__":

    Intro()
    # PauseScreen()
    # Settings()
    

    # maze=generate_maze()

     