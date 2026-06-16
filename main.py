from hero import Hero

# TUGAS 1 & 2: Buat banyak object dari 1 class
balmond = Hero("Balmond", "Warrior", 250)
claude = Hero("Claude", "Marksman", 150)
estes = Hero("Estes", "Support", 120)

goblin = Hero("ButoIjo", "Goblin", 60, "normal")
rajaIblis = Hero("Raja Iblis", "Boss", 400, "boss")

print("\n" + "="*30)
print("--- START SIMULASI CERITA ---")
print("="*30 + "\n")

# TUGAS 6: Alur Cerita
# 1. Lawan Goblin
balmond.attack(goblin, 70) # Goblin mati

# 2. Lawan Raja Iblis
claude.ultimate(rajaIblis) # Boss HP sisa 300
rajaIblis.attack(balmond, 40) # Balmond sisa 210
estes.heal(balmond) # Estes heal Balmond balik ke 250

# 3. Memicu Rage Mode (HP Boss 400, 50% nya adalah 200)
print("\n--- SERANGAN KOMBINASI ---")
balmond.ultimate(rajaIblis) # Boss HP sisa 200 (PAS 50%!) -> RAGE MODE AKTIF

# 4. Boss Rage Mode mengamuk (Damage jadi x2)
rajaIblis.ultimate(claude) # Damage 100 x 2 = 200. Claude mati!

# 5. Cek status karakter yang mati
print("\n--- CEK STATUS AKHIR ---")
print(balmond)
print(claude)
print(rajaIblis)