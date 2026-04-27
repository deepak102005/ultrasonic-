let distance = 0
makerbit.connectLcd(39)
basic.forever(function () {
    distance = sonar.ping(
    DigitalPin.P0,
    DigitalPin.P1,
    PingUnit.Centimeters
    )
    basic.pause(100)
    makerbit.showStringOnLcd1602("distance:", makerbit.position1602(LcdPosition1602.Pos1), 16)
    makerbit.showStringOnLcd1602("" + distance + "cm", makerbit.position1602(LcdPosition1602.Pos10), 16)
    makerbit.showStringOnLcd1602("distance:", makerbit.position1602(LcdPosition1602.Pos17), 16)
    makerbit.showStringOnLcd1602("" + Math.trunc(distance * 0.393701) + "\"inch\"", makerbit.position1602(LcdPosition1602.Pos26), 16)
})
