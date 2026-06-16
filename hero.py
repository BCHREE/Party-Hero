class Hero:
    def __init__(self, name, job, hp, hero_type="hero"):
        self.name = name
        self.job = job.capitalize()
        self.hp = hp
        self.max_hp = hp
        self.type = hero_type
        self.rage_mode_active = False # Flag buat Tugas 5
        
        if self.type == "boss" or self.type == "normal":
            print(f"🤷 {self.name} telah di summon!")
        else:
            print(f"🤷 [{self.job}] Hero {self.name} Menghilang dari lane!")

    def is_alive(self):
        return self.hp > 0

    def heal(self, target=None):
        if not self.is_alive():
            print(f"❌ {self.name} sudah mati, tidak bisa healing!")
            return
            
        penerima = target if target else self
        print(f"✨ {self.name} Meminum Potion / Memberi Heal")
        
        # Tugas 4: Role Support heal lebih besar
        heal_amount = 50 if self.job == "Support" else 20
        penerima.hp += heal_amount
        
        if penerima.hp > penerima.max_hp: 
            penerima.hp = penerima.max_hp
            
        print(f"HP {penerima.name} bertambah +{heal_amount}")

    def take_damage(self, damage):
        self.hp -= damage
        if self.hp < 0: self.hp = 0
        
        print(f"💥 {self.name} terkena {damage} damage")
        
        # TUGAS 5: Rage Mode 50% HP
        if self.type == "boss" and self.hp <= (self.max_hp / 2) and self.hp > 0:
            if not self.rage_mode_active:
                print(f"\n😈 {self.name} memasuki RAGE MODE! Darah di bawah 50%!")
                print(f"😈 Serangan {self.name} menjadi kritis!\n")
                self.rage_mode_active = True

        print(f"♥️ Sisa HP {self.name}: {self.hp}")
        if self.hp == 0:
            print(f"🚫 {self.name} tereliminasi dari arena!")

    def attack(self, enemy, damage=50):
        if not self.is_alive():
            print(f"❌ {self.name} sudah mati!")
            return

        final_dmg = damage
        # Buff damage jika Rage Mode aktif
        if self.type == "boss" and self.rage_mode_active:
            final_dmg *= 2

        print(f"⚔️ {self.name} menyerang {enemy.name}!")
        print(f"dengan damage {final_dmg} DMG")
        enemy.take_damage(final_dmg)

    def ultimate(self, enemy):
        """Gabungan semua skill ultimate hero kamu"""
        if not self.is_alive(): return
        
        dmg = 100
        if self.job == "Warrior":
            print(f"🔥 {self.name} menggunakan skill 3: GIGANTIC SLASH")
        elif self.job == "Marksman":
            print(f"🔫 {self.name} menggunakan skill 3: Blazing Duet")
        elif self.type == "boss":
            print(f"🔱 {self.name} menggunakan skill ultimate: GIGITAN RAJA IBLIS")
        
        self.attack(enemy, dmg)

    def __str__(self):
        status = "HIDUP" if self.hp > 0 else "MATI"
        return f"[{self.job}] {self.name} | HP: {self.hp}/{self.max_hp} | {status}"