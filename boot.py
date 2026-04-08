from bme680 import *
import time
from temperature import *
from display import *
from baseline_updates import *
from  iaq_calc import *
from Graph import *
from machine import I2C

blk = Pin(0, Pin.OUT)
blk.value(1)
#bme_vcc = Pin(25, Pin.OUT)
#bme_vcc.value(1)
#but = Pin(0, Pin.IN, Pin.PULL_UP)
def disp_toggle(light):
    print("GPIO 0 ist gedrückt")
    blk.value(not blk.value())

#but.irq(trigger=Pin.IRQ_FALLING, handler=disp_toggle)

tft.rotation(1)
# Bildschirm löschen
tft.fill(TFT.BLACK)

bme = BME680_I2C(I2C(scl= Pin(22),sda= Pin(21)))


#tft.image(0, 0, 128, 160,img)  # 2x2 Pixel

if __name__ == "__main__":
    temp_control = bme.temperature
    gas_base = load_baseline()
    cycle = 1

    while True:

        gas = bme.gas  # Ohm
        hum = bme.humidity  # %
        pressure = bme.pressure #Pa
        alt = bme.altitude #m
        temp = calibrate_temp(temp_control, bme.temperature, 50) #°C

        # --- IAQ Index ---
        iaq = calculate_iaq(gas, gas_base, hum)

        #add_iaq(iaq)

        #draw_header(iaq)
        #draw_values(iaq, hum, temp, pressure, gas)
        #draw_grid()
        #draw_graph(iaq)
        draw_dashboard(temp, hum, pressure, gas, iaq, [cycle])

        # Erste 5 min IAQ alle 2s zeichnen
        if(cycle < 150):
            add_iaq_value(iaq)
            draw_graph(iaq)

        # IAQ Speichern alle 5 min
        if cycle % 150 == 0:
            add_iaq_value(iaq)

        # IAQ Zeichnen alle 10 min
        if cycle % 300 == 0:
            draw_graph(iaq)

        # Baseline alle 20 min anpassen
        if cycle % 600 == 0:
            save_baseline(update_baseline(gas_base,gas))
            gas_base = load_baseline()
            print(gas_base)

        cycle += 1
        time.sleep_ms(50)
