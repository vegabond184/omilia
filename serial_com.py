import serial
import pyautogui

ser = serial.Serial(port='COM12', baudrate=115200, timeout=1)
while True:
    line = ser.readline() # Reads until a newline character is encountered
    print(line.decode())   

    try:
        value = int(line.decode())
        if value > 0:
            print("right") 
            pyautogui.press('Delete')
        if value < 1:
            print("enter")
            pyautogui.press('enter')
    except ValueError:
        pass
   
    
