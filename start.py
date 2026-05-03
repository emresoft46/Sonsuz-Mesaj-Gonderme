import time
import pyautogui


def mesaj_gonder(mesaj,adet):
    print("5 Saniye içinde mesaj kutusuna tıkla")
    time.sleep(5)


    for i in range(adet):
        pyautogui.write(mesaj)
        pyautogui.press("enter")
        time.sleep(0.5)

if __name__ == "__main__":
    mesaj_gonder("mesaj", 50)
