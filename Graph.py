import ST7735 as st7735
from machine import Pin, SPI
import random

# SPI & Display Setup (angepasst für ST7735)
#init spi, tft, blk, bme_vcc
spi = SPI(2, baudrate=20000000, polarity=0, phase=0, sck=Pin(18), mosi=Pin(23))#, miso=Pin(12))
tft =st7735.TFT(spi,2,4,5, [1, 2])
tft.initr()
tft.rgb(True)
tft.fill(st7735.TFT.BLACK)

# Graph Position & Größe
GRAPH_X = 85
GRAPH_Y = 50
GRAPH_W = 64
GRAPH_H = 70
MAX_POINTS = 30

iaq_values = [100] * MAX_POINTS  # Startwerte
last_index = 0

def avg(val):
    sum = 0
    for i in val:
        sum += i
    return sum / len(val)


def add_iaq_value(val):
    global last_index
    iaq_values[last_index] = val
    last_index = (last_index + 1) % MAX_POINTS

def draw_graph(iaq):
    # Hintergrund sauber löschen (innen)
    tft.fillrect((GRAPH_X+1, GRAPH_Y+1), (GRAPH_W-2, GRAPH_H-2), st7735.TFT.BLACK)

    min_val = min(iaq_values)
    max_val = max(iaq_values)

    # Stabiler Zoom
    if max_val - min_val < 20:
        max_val = min_val + 20

    # Startpunkt
    first_val = iaq_values[last_index]
    prev_x = GRAPH_X
    prev_y = GRAPH_Y + GRAPH_H - int((first_val - min_val) / (max_val - min_val) * GRAPH_H)

    for i in range(1, MAX_POINTS):
        idx = (last_index + i) % MAX_POINTS
        val = iaq_values[idx]

        x = GRAPH_X + int(i * (GRAPH_W - 1) / (MAX_POINTS - 1))
        y = GRAPH_Y + GRAPH_H - int((val - min_val) / (max_val - min_val) * GRAPH_H)

        # Farb-Logik
        if val <= 50:
            color = st7735.TFT.GREEN
        elif val <= 100:
            color = st7735.TFT.YELLOW
        else:
            color = st7735.TFT.RED

        tft.line((prev_x, prev_y), (x, y), color)

        prev_x = x
        prev_y = y

    # Rahmen
    tft.rect((GRAPH_X, GRAPH_Y), (GRAPH_W, GRAPH_H), st7735.TFT.WHITE)

def draw_old_graph(iaq):
    # Hintergrund des Graphen löschen
    tft.fillrect((GRAPH_X+1, GRAPH_Y+1), (GRAPH_W-1, GRAPH_H-2), st7735.TFT.BLACK)

    # Maximalwert für Skalierung (IAQ Index 0-500)
    max_iaq = 500
    prev_x = GRAPH_X
    prev_y = GRAPH_Y + int(1 * GRAPH_H) - int(iaq_values[0] / max(iaq_values) * (avg(iaq_values)/max(iaq_values) * GRAPH_H))

    for i in range(1, MAX_POINTS):
        idx = (last_index + i) % MAX_POINTS
        x = GRAPH_X + int(i * GRAPH_W / (MAX_POINTS - 1))
        y = GRAPH_Y + int(1 * GRAPH_H) - int(iaq_values[idx] / max(iaq_values) * (avg(iaq_values)/max(iaq_values) * GRAPH_H))

        # Linie zeichnen
        tft.line((prev_x, prev_y),(x, y), st7735.TFT.CYAN)

        prev_x = x
        prev_y = y

    # Rahmen um den Graphen
    tft.rect((GRAPH_X, GRAPH_Y), (GRAPH_W+1, GRAPH_H), st7735.TFT.WHITE)
