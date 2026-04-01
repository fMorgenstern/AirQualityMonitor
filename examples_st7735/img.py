f = open('testimg.bmp', 'rb')
img = f.read(60)
chars = 0
print(img)
for char in img:
    chars += 1
    print(f'{chars}. {char}')

for i in img:
    bgr = f.read(3)
    #for j in bgr:
    #    print()
    #tft._pushcolor(TFTColor(bgr[2],bgr[1],bgr[0]))