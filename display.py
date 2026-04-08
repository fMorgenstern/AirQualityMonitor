import sysfont
from ST7735 import TFT
from machine import Pin, SPI

#init spi, tft, blk, bme_vcc
spi = SPI(2,
          baudrate=20000000,
          polarity=0,
          phase=0,
          sck=Pin(4),
          mosi=Pin(5))#, miso=Pin(12))
tft = TFT(spi,
          3,
          2,
          1,
          [1, 2])
tft.initr()
tft.rgb(True)

def draw_dashboard(temp, hum, press, gas, iaq, arg):

    # Titel
    tft.text((5,5),"AIR QUALITY",TFT.WHITE,sysfont.sysfont, 2)

    # IAQ Farbe
    if iaq < 50:
        col = TFT.GREEN
        label = "GOOD "
    elif iaq < 100:
        col = TFT.YELLOW
        label = "OK   "
    else:
        col = TFT.RED
        label = "BAD  "

    #tft.fillrect((5, 25), (30 + (sysfont.sysfont["Width"]*len(str(int(iaq)))), sysfont.sysfont["Height"]), TFT.BLACK)
    tft.text((5,30),f"IAQ:{int(iaq)}   ", col, sysfont.sysfont, 1)
    tft.text((85,30), label, col, sysfont.sysfont, 1)

    #tft.text((80, 35),f"T: {arg[0]} C",TFT.CYAN,sysfont.sysfont)
    # Sensordaten
    tft.text((5,50),f"Temp: {round(temp,1)}C",TFT.CYAN,sysfont.sysfont)
    tft.text((5,70),f"Hum: {round(hum, 1)}%",TFT.CYAN,sysfont.sysfont)
    tft.text((5,90),f"Pres: {int(press)}hPa",TFT.CYAN,sysfont.sysfont)
    tft.text((5,110),f"Gas: {int(gas / 1000)}k",TFT.CYAN,sysfont.sysfont)