distance = 0
makerbit.connect_lcd(39)

def on_forever():
    global distance
    distance = sonar.ping(DigitalPin.P0, DigitalPin.P1, PingUnit.CENTIMETERS)
    basic.pause(100)
    makerbit.show_string_on_lcd1602("distance:", makerbit.position1602(LcdPosition1602.POS1), 16)
    makerbit.show_string_on_lcd1602("" + str(distance) + "cm",
        makerbit.position1602(LcdPosition1602.POS10),
        16)
    makerbit.show_string_on_lcd1602("distance:",
        makerbit.position1602(LcdPosition1602.POS17),
        16)
    makerbit.show_string_on_lcd1602("" + str(int(distance * 0.393701)) + "\"inch\"",
        makerbit.position1602(LcdPosition1602.POS26),
        16)
basic.forever(on_forever)
