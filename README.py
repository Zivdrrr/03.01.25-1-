# ============================================
# РАСИ - дають расові характеристики
# ============================================

class Human:
    """Людина - збалансовані характеристики"""
    race_name = "Людина"
    
    def __init__(self):
        # Расові бонуси
        self.strength_bonus = 0
        self.agility_bonus = 0
        self.intelligence_bonus = 0
        self.max_health_bonus = 10
        
        # Расова здібність
        self.adaptability = True
        super().__init__()
        
    def racial_ability(self):
        return f"{self.name} використовує людську адаптивність - отримує +10% досвіду"

class Elf:
    """Ельф - швидкість та спритність"""
    race_name = "Ельф"
    
    def __init__(self):
        # Расові бонуси
        self.strength_bonus = -2
        self.agility_bonus = 5
        self.intelligence_bonus = 3
        self.max_health_bonus = 0
        
        # Расова здібність
        self.night_vision = True
        super().__init__()
        
    def racial_ability(self):
        return f"{self.name} використовує ельфійську грацію - ухиляється від атаки"

class Dwarf:
    """Гном - сила та витривалість"""
    race_name = "Гном"
    
    def __init__(self):
        # Расові бонуси
        self.strength_bonus = 4
        self.agility_bonus = -2
        self.intelligence_bonus = 0
        self.max_health_bonus = 30
        
        # Расова здібність
        self.stone_skin = True
        super().__init__()
        
    def racial_ability(self):
        return f"{self.name} використовує гномячу стійкість - зменшує шкоду на 20%"


# ============================================
# КЛАСИ - дають професійні вміння
# ============================================

class Warrior:
    """Воїн - ближній бій та висока витривалість"""
    class_name = "Воїн"
    
    def __init__(self):
        # Базові характеристики класу
        self.base_health = 150
        self.base_attack = 40
        self.base_defense = 30
        
        # Професійні атрибути
        self.weapon = "Меч"
        self.armor_type = "Важка броня"
        super().__init__()
        
    def class_ability(self):
        damage = self.base_attack * 2
        return f"{self.name} використовує Потужний Удар на {damage} шкоди!"
    
    def special_attack(self):
        return f"{self.name} робить обертовий удар мечем!"

class Mage:
    """Маг - магічні закляття"""
    class_name = "Маг"
    
    def __init__(self):
        # Базові характеристики класу
        self.base_health = 80
        self.base_attack = 15
        self.base_defense = 10
        
        # Професійні атрибути
        self.weapon = "Посох"
        self.mana = 200
        super().__init__()
        
    def class_ability(self):
        if self.mana >= 50:
            self.mana -= 50
            return f"{self.name} кастує Вогняну Кулю на 80 шкоди! Мана: {self.mana}"
        return f"{self.name} не має мани для закляття"
    
    def special_attack(self):
        return f"{self.name} використовує магічну блискавку!"

class Ranger:
    """Рейнджер - дистанційні атаки та скритність"""
    class_name = "Рейнджер"
    
    def __init__(self):
        # Базові характеристики класу
        self.base_health = 100
        self.base_attack = 35
        self.base_defense = 15
        
        # Професійні атрибути
        self.weapon = "Лук"
        self.arrows = 50
        super().__init__()
        
    def class_ability(self):
        if self.arrows > 0:
            self.arrows -= 1
            return f"{self.name} робить точний постріл! Стріл залишилось: {self.arrows}"
        return f"{self.name} закінчились стріли"
    
    def special_attack(self):
        return f"{self.name} випускає град стріл!"


# ============================================
# БАЗОВИЙ ГЕРОЙ - загальна функціональність
# ============================================

class Hero:
    """Базовий клас для всіх героїв"""
    
    def __init__(self, name):
        self.name = name
        self.level = 1
        self.experience = 0
        
        # Викликаємо батьківські __init__
        # Тут спрацює MRO і ініціалізуються раса та клас
        super().__init__()
        
        # Обчислюємо фінальні характеристики
        self.max_health = self.base_health + self.max_health_bonus
        self.health = self.max_health
        self.attack = self.base_attack + self.strength_bonus
        self.defense = self.base_defense
        self.agility = 10 + self.agility_bonus
        self.intelligence = 10 + self.intelligence_bonus
    
    def get_info(self):
        return f"""
        ╔══════════════════════════════════════╗
          {self.name} - {self.race_name} {self.class_name}
        ╠══════════════════════════════════════╣
          Рівень: {self.level}
          HP: {self.health}/{self.max_health}
          Атака: {self.attack}
          Захист: {self.defense}
          Спритність: {self.agility}
          Інтелект: {self.intelligence}
          Зброя: {self.weapon}
        ╚══════════════════════════════════════╝
        """
    
# =========
# Міксинг 
# =========
class FireMixin:
    mixclass_name = "Піромант"
    def __init__(self):
        self.fire_damage = 15      #
        self.burn_duration = 3    
        self.burn_damage = 5      
        super().__init__()
    def mixclass_ability(self):
        return f"{getattr(self, 'name', 'Персонаж')} використовує здібність мікс-класу {self.mixclass_name}!"
        
    def ignite(self, target):
        if not hasattr(target, "health"):
            return f"Ціль {target} не може бути підпалена."

        total_burn = self.burn_damage * self.burn_duration
        target.health -= total_burn

        return (f"{self.name} підпалює {target.name}!\n"
                f"{target.name} отримує {total_burn} шкоди за {self.burn_duration} ходи.")

    def flame_burst(self, targets):
        log = []
        for t in targets:
            dmg = self.fire_damage
            t.health -= dmg
            log.append(f"{self.name} вражає {t.name} на {dmg} вогняної шкоди!")
        return "\n".join(log)

    def fire_attack(self, target):
        if hasattr(self, "attack"):
            dmg = self.attack + self.fire_damage
            target.health -= dmg
            return (f"{self.name} завдає {dmg} (фізична + вогняна) шкоди "
                    f"цілі {target.name}!")
        return f"{self.name} не може атакувати вогнем (немає атрибуту attack)"
        
class IceMixin:
    mixclass_name = "Кріомант"

    def __init__(self):
        self.ice_damage = 15
        self.freeze_duration = 2
        super().__init__()
    def mixclass_ability(self):
        return f"{getattr(self, 'name', 'Персонаж')} використовує здібність мікс-класу {self.mixclass_name}!"
        
    def mixclass_ability(self):
     def frost_bolt(self, target):
        if not hasattr(target, "apply_status"):
            return "Цю ціль не можна заморозити."

        target.apply_status(
            name="Freeze",
            duration=self.freeze_duration,
            effect_func=lambda t: setattr(t, "stunned", True)
        )

        return (f"{self.name} випускає крижану стрілу в {target.name}!\n"
                f"Шкода: {self.ice_damage}. {target.name} заморожений на {self.freeze_duration} ходи!")

    def ice_shield(self):
        self.defense += 12
        return f"{self.name} використовує крижаний щит! (+12 до захисту)"

        
class LightningMixin:
    mixclass_name = "Електромантія"
    def __init__(self):
        self.lightning_damage = 15 
        self.stun_duration = 3
        self.chain_decay = 0.7 
        self.charge = 0 
        self.charge_bonus = 5
        super().__init__()
    def mixclass_ability(self):
        return f"{getattr(self, 'name', 'Персонаж')} використовує здібність мікс-класу {self.mixclass_name}!"
        
    def gain_charge(self):
        self.charge += 1
        print(f"{getattr(self, 'name', 'Персонаж')} накопичує заряд! Поточний заряд: {self.charge}")

    def attack_with_charge(self, target, base_damage):
        if not hasattr(target, "health"):
            return f"Цю ціль не можна атакувати."

        total_damage = int(base_damage + self.charge * self.charge_bonus)
        target.health -= total_damage

        print(f"{getattr(self, 'name', 'Персонаж')} атакує {target.name} з бонусом {self.charge * self.charge_bonus} шкоди!")
        self.charge = 0
        return f"{target.name} отримує {total_damage} шкоди. Заряд скинуто."
        
    def chain_lightning(self, targets):
        damage = self.lightning_damage
        results = []
        for target in targets:
            if hasattr(target, "health"):
                target.health -= int(damage)
                damage *= self.chain_decay
                if damage < 1:
                    damage = 1
                results.append(f"{target.name} отримує {int(damage)} шкоди.")
        return "\n".join(results)

    def thunderstrike(self, target):
        if not hasattr(target, "apply_status"):
            return f"Цю ціль не можна атакувати."

        target.health -= self.lightning_damage

        target.apply_status(
            name="Stun",
            duration=self.stun_duration,
            effect_func=lambda t: setattr(t, "stunned", True)
        )

        return (f"{getattr(self, 'name', 'Персонаж')} випускає грозову стрілу в {target.name}!\n"
                f"Шкода: {self.lightning_damage}. {target.name} оглушений на {self.stun_duration} ходи!")
                

class HumanWarrior(Hero, Human, Warrior, FireMixin):
    pass


aldrich = HumanWarrior("Олдрік")
print(aldrich.get_info()) 
print(aldrich.class_ability())
print(aldrich.mixclass_ability())
print(aldrich.racial_ability())
