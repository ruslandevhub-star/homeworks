#H-1
def salem(name):
  print('Assalawma Aleykum',name)

salem('Dilnoza')
salem('Sardor')

#H-2
def pin_urinish(pinlar, pin="1234"):
    for i in range(len(pinlar)):
        if pinlar[i] == pin:
            return "Kirdingiz! Urinish: " + str(i + 1)
    return "Karta Ajayip!"

print(pin_urinish(["1111", "0000", "1234"]))
print(pin_urinish(["1111", "2222", "3333"])

#H-3
def pin_tekshir(kiritilgan, togri="1234"):
    natija = kiritilgan == togri
    return natija

print(pin_tekshir("1234"))
print(pin_tekshir("4321"))
