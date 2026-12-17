from robot import Robot
import random

# factory method (creates and returns an object):


def rumble(robots: list[Robot]):
    # things that can happen on every turn:
    # 1 of 3 attacks
    # activate shield
    # heal
    # restore energy
    total_attacks = 0
    while len(robots) > 1:
        total_attacks += 1
        attacker = random.choice(robots)
        # changed this!
        while True:
            defender = random.choice(robots)
            if defender != attacker:
                break
        possible_attacks = [attacker.heavy_attack,
                            attacker.standard_attack, attacker.random_attack]
        possible_recoveries = [attacker.activate_shield,
                               attacker.repair, attacker.recharge]
        if attacker.energy < 5:
            attacker.recharge()
            continue

        if random.randint(1, 10) < 8:  # change this from Mod 2 to favor attacking
            while True:
                attack = random.choice(possible_attacks)
                if attack(defender):
                    print(attacker)
                    print(defender)
                    break
        else:
            while True:
                recover = random.choice(possible_recoveries)
                if recover():
                    break
                else:
                    possible_recoveries.remove(recover)
            else:
                print("All possile recoveries exhausted")
        if not defender.is_alive():
            robots.remove(defender)

    print(f"After {total_attacks} total attacks, {robots[0].name} won!")


def introduce_battle(robots: list[Robot]):
    print("Welcome to the 2026 Robot Battle with the following Warriors!\n")
    for idx, bot in enumerate(robots):
        print(f"Warrior #{idx+1}")
        print(bot)


def get_robot(name):
    # (name: str, health: int = 100, attack_power: int = 20, energy: int = 50, shield: bool = False)
    health = random.randint(100, 300)
    attack_power = random.randint(10, 20)
    energy = random.randint(30, 50)
    shield = False
    return Robot(name, health, attack_power, energy, shield)


def play_game():
    names = ["Lucas", "Johntraviousdavious", "Jayson", "Rubber Squad Member", "Bumbo", "Isaac"]
    robots = []
    for name in names:
        robots.append(get_robot(name))
    introduce_battle(robots)
    rumble(robots)


if __name__ == "__main__":
    play_game()