
import pyautogui, sys
import time

pyautogui.PAUSE = 1     # Tempo de espera para execução de cada comando


# Abrir Whatsapp

pyautogui.press("win")
pyautogui.write("whatsapp")
pyautogui.press("backspace")
pyautogui.press("enter")


# Descobrir posição do mouse

#  x, y = pyautogui.position()
#  print ("Posicao atual do mouse:")
#  print ("x = "+str(x)+" y = "+str(y))


# Voltar para Área de Trabalho

time.sleep(2)
pyautogui.click(x = 1917, y = 1053)


# Abrir navegador Chrome

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("backspace")
pyautogui.press("enter")


# Voltar para Área de Trabalho

time.sleep(2)
pyautogui.click(x = 1917, y = 1053)



