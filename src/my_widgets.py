import pygame
import random as r
import numpy as np

class Button:


    def __init__(self,surface,callback,text:str=None,hover_color : tuple  =None,color : tuple=None,border_color : tuple=None,border_thickness=1,x : int =100,y : int =100,heigh:int=100,width:int =20 ,font:str="Arial",font_size:int =23,font_color:tuple=(70,70,70)):

        self.surface=surface
        self.hover_color = hover_color
        self.color= color

        self.border_color=  border_color
        self.border_thickness= border_thickness

        self.text=text

        self.callback=callback

        self.x=x
        self.y= y

        self.heigh= heigh
        self.width= width

        self.font_color=font_color

        self.rect=pygame.Rect(self.x,self.y,self.width,self.heigh)
        self.font=pygame.font.SysFont(font,font_size)

    def draw(self):

        mouse_pos = pygame.mouse.get_pos()
        if self.border_color != None:

            h=self.heigh+self.border_thickness
            w=self.width+self.border_thickness
            x=self.x -(self.border_thickness/2)
            y=self.y-(self.border_thickness/2)
            border= pygame.Rect(x,y,w,h)
            self.border_rect = pygame.draw.rect(self.surface,self.border_color,border)

        if self.rect.collidepoint(mouse_pos):
            pygame.draw.rect(self.surface, self.hover_color, self.rect)
        else:
            pygame.draw.rect(self.surface, self.color, self.rect)



        text_surface = self.font.render(self.text, True, self.font_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        self.surface.blit(text_surface, text_rect)

    def handle_event(self, event):

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                try:
                    self.callback()
                except Exception as e:
                    print(f"Error in button callback: {e}")

class Label:

    def __init__(self,surface,color,text:str=None,border_color:tuple=None,border_thickness:int=10,x : int =100,y : int =100,heigh:int=100,width:int =20 ,font:str="Arial",font_size:int =23,font_color:tuple=(70,70,70)):

        self.surface=surface
        self.text=text

        self.x=x
        self.y=y
        self.heigh=heigh
        self.width=width

        self.color=color
        self.border_color=border_color
        self.border_thickness=border_thickness
        self.font_color=font_color

        self.font=pygame.font.SysFont(font,font_size)
        self.rect=pygame.Rect(x,y,self.width,self.heigh)

    def draw(self):

        if self.border_color != None:

            h=self.heigh+self.border_thickness
            w=self.width+self.border_thickness
            x=self.x -(self.border_thickness/2)
            y=self.y-(self.border_thickness/2)
            border= pygame.Rect(x,y,w,h)
            self.border_rect = pygame.draw.rect(self.surface,self.border_color,border)

       

        pygame.draw.rect(self.surface,self.color,self.rect)
        
        if self.text != None:

            text_surface = self.font.render(self.text, True, self.font_color)
            text_rect = text_surface.get_rect(center=self.rect.center)
            self.surface.blit(text_surface, text_rect)







x=0
y=0
h=10
w=10

class Player_char:



    def __init__(self,size_x,size_y,screen,speed:int=10,color:tuple=(50,60,70),plus_x:pygame=pygame.K_UP,minus_x:pygame=pygame.K_DOWN,plus_y:pygame=pygame.K_LEFT,minus_y:pygame=pygame.K_RIGHT,y:int=0,x:int=0,w:int=50,h:int=50,tail: bool=False,image :pygame.image=None):



        self.plus_x=plus_x
        self.minus_x=minus_x
        self.plus_y =plus_y
        self.minus_y=minus_y
        self.speed=speed

        self.size_x=size_x
        self.size_y=size_y
        self.x=x
        self.y=y
        self.screen=screen
        self.color=color
        self.image=image
        self.tail=tail
        self.bounds = pygame.Rect(0,0,size_x,size_y)
        
        

        self.char= pygame.Rect(x,y,w,h)
        self._drawing()
        
    players_rect=[]
    players_color=[]
    true_rects=[]
    

    players_info=[players_rect,players_color,true_rects]


    def append_lists(self,col):

        self.players_rect.append(self.char)
        self.players_color.append(col)
        self.true_rects.append(self.char)

    def display_list(self,col):

        self.char=pygame.Rect(self.y,self.x,w,h)

        if len(self.players_rect)==0 or self.players_rect[-1] != self.char :

            self.append_lists(col)
        
        elif self.players_color[-1] != col:

            # print(f"{self.players_color}appednkkkkkkkkkkkkkkkkk")
            self.players_color[-1]=col


        index_diff=0

        for index,info in enumerate(self.players_color):  
            
            # if info==None:
            #     index_diff+=1
                
  

            # else:
            
            if info!=None and self.true_rects[index] !=None:
                
                # rect_index= index-index_diff
                # print(f"index_diff {index_diff} rect_index {rect_index} index {index} lencolors {len(self.players_color)} len rect {len(self.players_rect)}")
                # play_rec : pygame.Rect= self.players_rect[index]
                play_rec : pygame.Rect= self.true_rects[index]
                play_rec.clamp_ip(self.bounds)
                pygame.draw.rect(self.screen,info,play_rec)


            

# button drawing - self.tail is sequence of past players if false only current plaeyr is drawed
    def _drawing(self,col : tuple=None,image: pygame.image=None):
        
        if col == None:
            col=self.color

        if image==None:
            image=self.image

        if self.tail:
            self.display_list(col)
        else:
            self.char.clamp_ip(self.bounds)
            pygame.draw.rect(self.screen,col,self.char)

        if image!=None:
            img_rect= image.get_rect()
            
            x=(self.players_rect[-1].x-img_rect.height/2)+5
        
            y=(self.players_rect[-1].y-img_rect.width/2)
            rect=pygame.Rect(x,y,self.players_rect[-1].width,self.players_rect[-1].height)
            self.screen.blit(image,rect)



        return self.char

    def move(self,plus_x_image:pygame.image=None,minus_x_image:pygame.image=None,plus_y_image:pygame.image=None,minus_y_image:pygame.image=None):

        keys=pygame.key.get_pressed()

        if keys[self.plus_x]:
            self.x-=self.speed
            self._draw_image(minus_x_image)

        if keys[self.minus_x]:
            
            self.x+=self.speed
            self._draw_image(plus_x_image)
            
        if keys[self.plus_y]:
            self.y-=self.speed
            self._draw_image(minus_y_image)

        if keys[self.minus_y]:
            self.y+=self.speed
            self._draw_image(plus_y_image)
        
        if self.x <= 0:
            self.x=0
            
        elif self.x >=self.size_x:
            self.x=self.size_x

        if self.y <= 0:
            self.y=0
        elif self.x >=self.size_y:
            self.y=self.size_y

    def _draw_image(self,image):

        if image!=None:
            self.image=image

            self._drawing(image=image)


        

        # clamp.ip is not working(probably because of starter x and y positon and not whole size)


        
class Numpy_screen:

    def __init__(self, screen,size_x,size_y,array : np.ndarray,col=None,row=None,auto : bool=True, color_labels : dict=None, image_labels : dict=None ):#value : tuple of rgb alue inside dict

        self.array=array
        self.col=col
        self.row=row
        self.screen=screen

        self.size_y=size_y
        self.size_x=size_x

        self.color_labels=color_labels
        self.image_labels=image_labels

        if self.array.ndim == 1 and not auto :

            
            self._prepare_array()

        elif self.array.ndim !=1 or auto:


            if not isinstance(self.row,int) and not isinstance(self.col,int):

                self.row,self.col=self.array.shape

            self._make_cell()


        else:
            print("col and row must be int")


    def _make_cell(self):# het height and width of each cell

            self.heigh= self.size_x / self.row
            self.width= self.size_y / self.col
            self.create_maze(self.screen)

    def _prepare_array(self):#prepare the shape of array to fit into size

        
        frames=self.get_frame(self.array)

        # if len(frames) ==1:

        #     removed_arr=np.delete(self.array,-1)
        #     frames=self.get_frame(removed_arr)


        frame=tuple(frames[-1])
        self.array= np.reshape(self.array,frame)

        if self.row==None or self.col ==None:

            self.row,self.col=frame

        self._make_cell()


    def decide(self,d,ud):
        skip=False
        if len(ud)!= 0:
            for i in  ud:
                if d % i ==0:

                    skip=True

        return skip

    def get_frame(self,arr):# get the size of x and y in array to show in rect
        root=[]
        undiv_numbs =[]
        num=len(arr)

    
        for div in range(num):
            div=div+1

            skip =self.decide(div,undiv_numbs)

            for i in root:
                for a in i:
                    if a == div:
                        return root
            if num % div == 0 and skip==False :

                root_num = num / div 
                sub_root=[int(root_num),div]
                root.append(sub_root)
            else:
                undiv_numbs.append(div)

    cells_info=[]
    cells_rects=[]

    def default_colors(self,info):

        max_val= np.max(self.array)
        raw_color=(info/ max_val)*255
        self.color=((255-raw_color)/2,(255-raw_color)/2,raw_color)


    def check_color_labels(self):


        label=self.color_labels

        if not label:

            return False
        else:

            return True

        
    def chosen_colors(self,info):
        
        self.color=self.color_labels[info]


    def create_maze(self,screen):

        x=0
        y=0

        for r in range(self.row):

            for c in range(self.col):

                cell= pygame.Rect(x,y,self.width,self.heigh)
                current_cell_info=self.array[r][c]

                self.cells_rects.append(cell)
                self.cells_info.append(int(current_cell_info))
    
                if  self.check_color_labels() == False:

                    self.default_colors(current_cell_info)
                else:
                    
                    self.chosen_colors(current_cell_info)
                pygame.draw.rect(screen,self.color,cell)

                if self.image_labels!=None :
                    try:
                        self.screen.blit(self.image_labels[current_cell_info],cell)
                    except:
                        print(f"label not found in dict{current_cell_info}")
                x+=self.width

            y+=self.heigh
            x=0

class Random_char:  

    def __init__(self,size_x:int,size_y:int,color:tuple,x :int=0,y: int=0, w:int=50,h:int=50):

        self.size_x=size_x
        self.size_y=size_y

        self.color=color

        self.x=x
        self.y=y
        self.h=h
        self.w=w
    
        self.target_x= r.randint(0,self.size_x)
        self.target_y= r.randint(0,self.size_y)
        self.cycle_number=0
        self.old_step=None

        self.rect=pygame.Rect(self.x,self.y,self.w,self.h)

        

    rect: pygame.Rect

    def generate_target_x(self):

        self.target_x= r.randint(0,self.size_x)

    def generate_target_y(self):

        self.target_y =r.randint(0,self.size_y)

    #check if step is decimal

    def is_decimal(self,number):

        # if decimal comma isnt found find() returns -1
        string_number=str(number)
        decimal_comma= string_number.find(".")

        if decimal_comma != -1:
            return True
        else:
            return False

    def create_position(self,screen,step : float =1,image : pygame.image=None):
        # create position was called for first time, cycle is created(when will step increase)
        
        if self.is_decimal(step) and step !=self.old_step:

            self.cycle_period= int(10/step)

        # step is decimal and also step will increase because of reaching cycle end
        elif self.is_decimal(step) and self.cycle_number==self.cycle_period:

            self.make_step(step)
            self.cycle_number=0
        #step is int
        elif not self.is_decimal(step):

            self.make_step(step)

        
        self.cycle_number +=1 #check if step is new or is called for first time
        self.old_step=step
        self.draw(screen,image)
# make step is vital because else would rect stuck in loop
    def make_step(self,step):

        if self.x - self.target_x <0 and abs(self.x - self.target_x) > step: # target_x is bigger then x and their differnce is bigger then step

            self.x +=step

        elif  self.x - self.target_x > 0 and self.x - self.target_x > step: # target_x is smaller then x and their differnce is bigger then step


            self.x -=step

        else:#their difference is smaller then step therefore new targt is generated

            self.generate_target_x()


        if self.y - self.target_y <0 and abs(self.y - self.target_y) >step:# target_y is bigger then y and their differnce is bigger then step


            self.y +=step

        elif self.y - self.target_y >0 and self.y - self.target_y >step:# target_y is smaller then y and their differnce is bigger then step


            self.y -=step

        else:#their difference is smaller then step therefore new targt is generated

            self.generate_target_y()

    def draw(self,screen,image):


        self.rect= pygame.Rect(self.x,self.y,self.w,self.h)
        pygame.draw.rect(screen,self.color,self.rect)

        if image!=None:

            screen.blit(image,self.rect)
    

        





