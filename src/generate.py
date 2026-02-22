import numpy as np 
import random as r

def make_array(row,colum):

    arr = np.zeros((row,colum))
    flat_arr= np.ravel(arr)
    # row,colum = arr.shape
    first_layer=_generate_first_layer(flat_arr).reshape((row,colum))
    main_index=_get_index(first_layer,6)


    second_layer=_generate_second_layer(first_layer,main_index)

    third_layer=_generate_third_layer(second_layer)
    print(third_layer)

    return arr

def _generate_first_layer(arr) -> np.ndarray:

    size=r.randrange(4,5)
    arr[np.random.randint(0,len(arr),size=(3,size))]=6
    return arr

def _get_index(arr,val) ->list:

    index=[]
    for ri,row_arr in enumerate(arr):
        for i,v in enumerate(row_arr):
            if v==val:
                single_info=(ri,i)
                index.append(single_info)
    return index

def _get_index_of_wrap(value_list,arr:np.ndarray,step,index_list)->list:

    index=[]

    for i,value in enumerate(value_list):
        # print(index_list[i])
        # if arr[index_list[i]]==6:
        #     index.append(10)
            
        if value > 0 and step <0:#step is negative and value is bigger than 0
                value+=step
                index.append(value)
        elif value < 4 and step >0:# step is positive and value is smaller than 4
                value+=step
                index.append(value)
        else:
             index.append(value)
        
    return index




def _generate_second_layer(arr,index_list) -> np.ndarray:
    
    # for index in index_list:

    #     if index + 1<

    x_values=[s[1] for s in index_list ] #index_list[::1][0]
    y_values=[s[0] for s in index_list ]# y_values=index_list[::1][1]


    left_values=_get_index_of_wrap(x_values,arr,1,index_list)
    right_values=_get_index_of_wrap(x_values,arr,-1,index_list)

    top_values=_get_index_of_wrap(y_values,arr,1,index_list)
    bottom_values=_get_index_of_wrap(y_values,arr,-1,index_list)



    # corr_left_values,corr_y_values_left=_correct_index(left_values,y_values,10)#this is totally useless dont know what i was thinking about
    # corr_right_values,corr_y_values_right=_correct_index(right_values,y_values,10)
    # corr_top_values,corr_x_values_top=_correct_index(top_values,x_values,10)
    # corr_bottom_values,corr_x_values_bottom=_correct_index(bottom_values,x_values,10)

    arr= _change_index(arr,y_values,left_values,1)
    arr= _change_index(arr,y_values,right_values,2)

    arr= _change_index(arr,top_values,x_values,3)
    arr= _change_index(arr,bottom_values,x_values,4)

    return arr

def _generate_random(arr:np.ndarray,value)->np.ndarray:
    


    indicies= np.array(np.where(arr==value))
    print(indicies[0])

    target_positons= np.reshape(indicies,(indicies.shape[1],indicies.shape[0]))
    count=r.randint(1,3)
    index=[]
    for loop in range(count):
         index.append(r.randrange(0,indicies.shape[1]))
    print(index)
    arr[indicies[0][index],indicies[1][index]]=15

    return arr

def _change_index(arr:np.ndarray,y,x,value) ->np.ndarray:
     
    for i,element in enumerate(y):

        if arr[element,x[i]] ==6:
             arr[element,x[i]]=6

        elif value ==2:
             
            if arr[element,x[i]]==1:
                arr[element,x[i]]=7
        elif value==3:
             
            if arr[element,x[i]]==1:
                  arr[element,x[i]]=8

            elif arr[element,x[i]]==2:
                 arr[element,x[i]]=10
            
            elif arr[element,x[i]]==7:
                 arr[element,x[i]]=13


        elif value==4:
             
            if arr[element,x[i]]==1:
                arr[element,x[i]]=9

            elif arr[element,x[i]]==2:
                 arr[element,x[i]]=11

            elif arr[element,x[i]]==3:
                 arr[element,x[i]]=12

            elif arr[element,x[i]]==7:
                 arr[element,x[i]]=14

            elif arr[element,x[i]]==8:
                 arr[element,x[i]]=22

            elif arr[element,x[i]]==10:
                arr[element,x[i]]=23

            elif arr[element,x[i]]==13:
                 arr[element,x[i]]=24


        # elif arr[element,x[i]] ==1:#  |0
             

        #     if value==2:
        #           arr[element,x[i]]=7
        #     if value==3:
        #         arr[element,x[i]]=8
        #     if value==4:
        #         arr[element,x[i]]=9
            

        # elif arr[element,x[i]] ==2:


        #     if value==3:
        #         arr[element,x[i]]=10
        #     if value==4:
        #         arr[element,x[i]]=11

        # elif arr[element,x[i]] ==3:
             
        #      if value==4:
        #           arr[element,x[i]]=12

        # elif arr[element,x[i]] ==7:
        #     if value==4:
        #         arr[element,x[i]]=13
        #     if value==3:
        #          arr[element,x[i]]=14
            

        # elif arr[element,x[i]]==8:
        #     if value==2:
        #          arr[element,x[i]]=13

        # elif arr[element,x[i]]==10:
        #      if value==1:
        #           arr[element,x[i]]=13

        # elif arr[element,x[i]]==12:
        #     if value==1:
        #          arr[element,x[i]]=15
              


        if arr[element,x[i]]==0:
             arr[element,x[i]]=value
    return arr

def _generate_third_layer(arr:np.ndarray):   
     
    arr=_generate_random(arr,0)

    return arr

    
    # arr[]












if __name__=="__main__":

    make_array(5,5)

# for single_row in range(row):

#     len=r.randint(0,colum)
#     start_index=(0,colum)
#     end_index=(start_index,colum)


#     arr[single_row][start_index]=1
#     arr[single_row][end_index]=1


