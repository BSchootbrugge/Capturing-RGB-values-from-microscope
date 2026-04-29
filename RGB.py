#import the modules
import pyautogui
import time
import keyboard
import pandas as pd
import numpy as np

#put the calibration vallues here
Slidec = 338.00
Xc = -21.9696
Yc = -14.8033
Rc = 191
Gc = 139
Bc = 5

#give the user the calibration data
print('The calibration slide is', Slidec)
print('The coordinates are', 'X =', Xc, 'Y =', Yc)
print('The RGB =', '[', Rc, Gc, Bc, ']')

#get variables
Sample = input('what is the sample Nr?___')
Spore_Num = int(input('what number do you want to start at?___'))
row=0
col=0

#ask for background vallues123
Rb = float(input("give the Background Red vallue:___"))
Gb = float(input("give the Background Green vallue:___"))
Bb = float(input("give the Background Blue vallue:___"))

#create the RGB matrix from reading existing data from an excel file
RGB = pd.read_excel('e:/Scriptie/RGB_Data.xlsx')

#create a header for the excel file
Header = np.array(['Sample_nr','Spore_nr','R','G','B','Y','PDI'])

#make sure the user knows that the program is running
print('program running...')


#I dont know what this does
def print_no_newline(string):
    import sys
    sys.stdout.write("\r")
    sys.stdout.write(string)
    sys.stdout.flush()
try:
    
    #Create a while loop to have this code works continuesly
    while True:
        #create a counter to make sure each vallue is only stored once
        i=0
        
        #Check if the keyboard shortcut is pressed
        while keyboard.is_pressed ('ctrl') and keyboard.is_pressed('shift'):
            
            if i<1:
                Spore_Num = Spore_Num +1
                
                #If the keyboard shorcut is pressed record the coordinates of the cursur and read the RGB vallue
                x, y = pyautogui.position()
                pixelColor = pyautogui.screenshot().getpixel((x, y))
                
                #get the RGB vallues and do calcualtions
                R=pixelColor[0]
                G=pixelColor[1]
                B=pixelColor[2]
                Y=(0.299*R*255/Rb)+(0.587*G*255/Gb)+(0.114*B*255/Bb)
                PDI=100-(100*Y/255)
                
                #save the calculated vallues in an array
                NewRGB = np.array([Sample, Spore_Num, R, G, B, Y, PDI])
                RGB = np.vstack((RGB, NewRGB))
                
                #Save the RGB array in a file
                df = pd.DataFrame(RGB, columns=list(Header))
                df.to_excel(excel_writer = "e:/Scriptie/RGB_Data.xlsx", sheet_name="Sheet1", startrow=row, startcol=col, index=False)
                
                #have a display so that the user knows that something happend
                print('Sample:', Sample, ',', Spore_Num , 'RGB = [', NewRGB[2], NewRGB[3], NewRGB[4], '] has been saved')
                

                #count how many times it has been recorded
                i = i+1
except KeyboardInterrupt:
    
    #save the RGB array again, just in case
    df = pd.DataFrame(RGB, columns=list(Header))
    df.to_excel(excel_writer = "e:/Scriptie/RGB_Data.xlsx", sheet_name="Sheet1", startrow=row, startcol=col, index=False)
    print("\nDone...")