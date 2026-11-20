# Misura il valore di heading_correction per questo hub.
# 1. Appoggia il robot contro un bordo e non toccarlo finche' la luce e' arancione
# 2. Luce verde: premi il tasto DESTRO
# 3. Luce blu: gira il robot a mano di 5 giri interi in senso orario (il display conta i giri)
#    e riappoggialo contro lo stesso bordo, nella stessa posizione
# 4. Premi di nuovo il tasto DESTRO: il valore viene stampato sul PC
# Poi in Esegui.py e Test.py: Tuff.imu.settings(heading_correction=VALORE)

from pybricks.hubs import PrimeHub
from pybricks.parameters import Axis, Button, Color
from pybricks.tools import wait

Giri = 5
# Deve essere montato come in Esegui.py
Tuff = PrimeHub(top_side=Axis.Y, front_side=Axis.Z)

def Rotazione():
    # Gradi in senso orario, senza la correzione di scala
    return Tuff.imu.rotation(-Axis.Z, calibrated=False)

def AspettaTasto(Inizio=None):
    while Button.RIGHT not in Tuff.buttons.pressed():
        if Inizio is not None:
            Tuff.display.number(round((Rotazione() - Inizio) / 360))
        wait(20)
    while Button.RIGHT in Tuff.buttons.pressed():
        wait(20)

print("Calibrazione: non toccare il robot (luce arancione)")
Tuff.light.on(Color.ORANGE)
while not Tuff.imu.ready():
    wait(10)
Tuff.light.on(Color.GREEN)
print("Pronto: premi il tasto DESTRO")
AspettaTasto()

Inizio = Rotazione()
Tuff.light.on(Color.BLUE)
print("Gira il robot di", Giri, "giri in senso orario, riappoggialo al bordo e premi il tasto DESTRO")
AspettaTasto(Inizio)
wait(300)

Totale = Rotazione() - Inizio
Valore = abs(Totale) / Giri
Tuff.light.on(Color.GREEN)
print("Gradi letti in totale:", round(Totale, 1))
print("heading_correction =", round(Valore, 1))
if abs(Valore - 360) > 15:
    print("ATTENZIONE: valore lontano da 360, forse i giri non erano", Giri, "o il robot e' stato girato al contrario")
