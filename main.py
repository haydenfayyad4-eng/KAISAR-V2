from pengetahuan import otak_awal
from pekerja import Hayden

hayden = Hayden(otak_awal)
print("Hayden V2.1 dah hidup! Taip 'bye' untuk stop")

while True:
    cakap = input("\nAdam: ").strip().lower()
    if cakap == "bye":
        hayden.simpan()
        print("Hayden: Bye Adam!")
        break
    if cakap.startswith("ajar "):
        benda = cakap.replace("ajar ", "")
        jawapan = input("Hayden: Aku nak jawab apa? ")
        print("Hayden: " + hayden.belajar(benda, jawapan))
        continue
    jawapan = hayden.jawab(cakap)
    print("Hayden: " + jawapan)
    hayden.belajar_sendiri(cakap, jawapan)
