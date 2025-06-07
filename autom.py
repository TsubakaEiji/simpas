import pyautogui as pa
import time
pa.PAUSE = 9


with open('simpas.txt', 'r') as arquivo:
    for linha in arquivo:
        codigo = linha.split(',')[0]
        pa.write(codigo)
        pa.press('tab')
        quantidade = linha.split(',')[1]        
        pa.write(quantidade)
        pa.hotkey('alt' , 'i', duration=0.4)