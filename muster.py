from machine import Pin, SPI

import sysfont
from ST7735 import TFT
import time
#import fonts as font

spi = SPI(2, baudrate=20000000, polarity=0, phase=0, sck=Pin(4), mosi=Pin(5))#, miso=Pin(12))
tft =TFT(spi,3,2,1, [1, 2])
blk = Pin(0, Pin.OUT)
blk.value(1)
tft.initr()
tft.rgb(True)

tft.rotation(1)
# Bildschirm löschen
tft.fill(TFT.BLACK)

img = bytearray([
    0xF8, 0x00,  # Rot
    0x00, 0xFC,  # Grün
    0x00, 0x1F,  # Blau
    0xFF, 0xFF   # Weiß
])

tft.image(12, 12, 1, 1, img)  # 2x2 Pixel

text = "ABCDEFGHIJKLMNO"

# Farbverlauf erzeugen
#for i in range(len(text)):
#    r = int(255 * i / len(text))
#    g = 50
#    b = 255 - r
#  def text( self, aPos, aString, aColor, aFont, aSize = 1, nowrap = False ) :
x= 0#(128 - len(text)*sysfont.sysfont["Width"])//2
y = 0

#for c in text:
tft.text(
    aPos= (x, y),
    aString=text,
    aColor= TFT.GREEN,#color(r, g, b),
    aFont=sysfont.sysfont,
    aSize=2
)
