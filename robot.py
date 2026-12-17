import random

class Robot:
    """
    Rules:
    A robot can attack another robot if it's health is above 0
    A destroyed robot (health: 0), cannot be attacked any more
    A basic attack on an unsheilded bot will deliver full attack power and cost 10 energy
    If the victim has a shied equipt, only half the attack power is delivered

    repair() -> restore 20 health, but costs 15 energy
    recharge() -> restores between 25 and 50 energy
    activate_shield() -> activates a shield at a cost of 10 energy
    deactivate_shield() -> deactivates the shield (if activated)
    heavy_attack(opponent) -> twice the normal damage for 25 energy
    """

    # class level variables - shared by all instances (objects) of the class
    MAX_HEALTH = 100
    MAX_ENERGY = 100
    MAX_ATTACK = 100
    STANDARD_ATTACK_COST = 10
    RANDOM_ATTACK_COST = 5
    HEAVY_ATTACK_COST = 25
    REPAIR_COST = 15
    SHIELD_COST = 10

    def __init__(self, name: str, health: int = 100,
                 attack_power: int = 20, energy: int = 50, shield: bool = False):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.energy = energy
        self.shield = shield

    def is_alive(self) -> bool:
        return self.health > 0

    def take_damage(self, damage: int) -> int:
        if self.shield:
            damage = damage // 2
            self.deactivate_shield()
        max_damage = min(self.health, damage)
        self.health -= max_damage
        return max_damage

    def can_attack(self, other_robot, energy_cost) -> bool:
        if not self.is_alive():
            print("Destroyed robots cannot attack")
            return False
        elif not other_robot.is_alive():
            print(
                f"{self.name} is a terrible robot it attacked an already destroyed robot")
            return False
        elif self.energy < energy_cost:
            print(
                f"{self.name} does not have the energy to attack current: ({self.energy}) cost: ({energy_cost})")
            return False
        else:
            return True

    def standard_attack(self, other_robot: Robot) -> bool:
        if self.can_attack(other_robot, Robot.STANDARD_ATTACK_COST):
            self.energy -= Robot.STANDARD_ATTACK_COST
            damage = other_robot.take_damage(self.attack_power)
            print(
                f"{self.name} just attacked {other_robot.name} delivering {damage} damage!")
            if not other_robot.is_alive():
                print(f"{self.name} just destroyed {other_robot.name}")
            return True
        return False

    def random_attack(self, other_robot: Robot) -> bool:
        if self.can_attack(other_robot, Robot.RANDOM_ATTACK_COST):
            hit_power = random.randint(0, self.attack_power)
            self.energy -= Robot.RANDOM_ATTACK_COST
            damage = other_robot.take_damage(hit_power)
            print(
                f"{self.name} struck {other_robot.name} with a force of {hit_power} delivering {damage} damage")
            return True
        else:
            return False

    def repair(self) -> bool:
        if self.energy >= Robot.REPAIR_COST and self.is_alive() and self.health < Robot.MAX_HEALTH:
            self.health = min(Robot.MAX_HEALTH, self.health + 20)
            self.energy -= Robot.REPAIR_COST
            print(f"{self.name} repaired")
            return True
        else:
            return False

    def recharge(self) -> bool:
        if self.energy >= Robot.MAX_ENERGY:
            return False
        recharge_energy = random.randint(25, 50)
        self.energy += recharge_energy
        self.energy = min(Robot.MAX_ENERGY, self.energy)
        print(f"{self.name} recharged by {recharge_energy}")
        return True

    def activate_shield(self) -> bool:
        if not self.shield:
            if self.energy >= Robot.SHIELD_COST:
                self.shield = True
                self.energy -= Robot.SHIELD_COST
                print(f"{self.name} Shield Activated")
                return True
        return False

    def deactivate_shield(self) -> None:
        self.shield = False

    def heavy_attack(self, other_robot: Robot) -> bool:
        if self.can_attack(other_robot, Robot.HEAVY_ATTACK_COST):
            self.energy -= Robot.HEAVY_ATTACK_COST
            damage = other_robot.take_damage(self.attack_power * 2)
            print(
                f"{self.name} just attacked {other_robot.name} delivering {damage} damage!")
            if not other_robot.is_alive():
                print(f"{self.name} just destroyed {other_robot.name}")
            return True
        return False

    @property
    def energy(self) -> int:
        return self._energy

    @energy.setter
    def energy(self, value: int) -> None:
        if not isinstance(value, int):
            raise TypeError("energy must be an int")
        if value < 0:
            raise ValueError(f"energy cannot be negative (got {value})")
        self._energy = min(value, Robot.MAX_ENERGY)

    @property
    def attack_power(self) -> int:
        return self._attack_power

    @attack_power.setter
    def attack_power(self, value: int) -> None:
        if not isinstance(value, int):
            raise TypeError("attack_power must be an int")
        if value < 0:
            raise ValueError(f"attack_power cannot be negative (got {value})")
        self._attack_power = min(value, Robot.MAX_ATTACK)

    # dunder method __str__:
    # override the base level __str__ method so when we cast our object to a string,
    # it shows this:

    def __str__(self):
        pretty = {"_energy": "energy", "_attack_power": "attack_power"}
        lines = []
        for key, val in vars(self).items():
            label = pretty.get(key, key)
            lines.append(f"{label.ljust(15)} | {val}")
        return "\n".join(lines) + "\n"


if __name__ == "__main__":
    robot1 = Robot("Cheese")
    robot2 = Robot("Crackers", 100, 15, 40, True)
    robot2.shield = False
    print(robot1)
    print(robot2.is_alive())
    robot1.standard_attack(robot2)