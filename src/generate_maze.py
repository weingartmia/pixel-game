import matplotlib.pyplot as plt
import numpy as np
import random as r






def return_index(index):

    if isinstance(index,list):


            num=r.randint(0,len(index))
            index=index[num-1]

    return index
              

def generate_maze():

    maze= np.ones((5,5))
    target= r.randint(0,4)
    end=r.randint(0,4)
    size=5
    index=0

    for row in range(size):

        end = end if end != target else r.randint(0,4)

        if row ==1 or row ==3 or end==target:

            index=return_index(index)
            target=index
            end=target

        elif end > target:

            index= list(range(target,end+1))
            target=end  

        elif end<target:

            index= list(range(end,target+1))
            target=end  
       
        maze[row][index]= 0
        
    # plt.imshow(maze)
    # plt.show()
    return maze