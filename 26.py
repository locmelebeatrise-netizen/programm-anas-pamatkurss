""""
(docstring, 2.4 stunda) 
Spēles nosaukums trakās bites
Autors:Beatrise Ločmele
Datums:2.12.2026
"""
vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))
rezultats = (speks ** 2) * veiksme
rezultats = (speks % 2) * veiksme
print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")
""" 
** nozīmē ka notiek kāpināšana, skaitļa reizināšana pašam ar sevi
% nozīmē "atlikums", cik paliek pāri dalot skaitļus
// nozīmē dalīšanu un atmet decimāldaļu
"""
