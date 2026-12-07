# HAYDEN V2 - MAIN
from pengetahuan import otak_awal
from pekerja import Hayden

hayden = Hayden(otak_awal)
print("Hayden V2 dah hidup!")
print("Command: ajar | gambar | apa kau faham | lupa | bye")

while True:
    cakap = input("\nAdam: ").strip()
    if not cakap: continue
    low = cakap.lower()

    if low == "bye":
        print(f"Hayden: Bye Adam! Aku dah belajar {hayden.count_ilmu()} benda dari kau.")
        break
    if low == "apa kau faham":
        for v in hayden.tengok_ilmu(): print(f" - {v}")
        continue
    if low == "lupa":
        hayden.lupa_semua()
        print("Hayden: Ok aku dah lupa semua.")
        continue
    if low.startswith("ajar "):
        benda = low.replace("ajar ", "")
        j = input("Hayden: Aku nak jawab apa? ")
        print("Hayden: " + hayden.belajar(benda, j))
        continue
    if low.startswith("gambar "):
        print("Hayden: " + hayden.buat_gambar(cakap[7:]))
        continue

    print("Hayden: " + hayden.jawab(cakap))
