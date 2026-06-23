import random


def get_player_achievements():
    lists = [
        'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner', 'Survivor',
        'Master Explorer', 'Treasure Hunter', 'Unstoppable', 'First Steps', 'Collector Supreme',
        'Untouchable', 'Sharp Mind', 'Boss Slayer'
    ]

    alice = set()
    bob = set()
    charlie = set()
    dylan = set()

    i = 0
    while(i <= 6):
        alice.add(random.choice(lists))
        i += 1

    i = 0
    while(i <= 7):
        bob.add(random.choice(lists))
        i += 1

    i = 0
    while(i <= 9):
        charlie.add(random.choice(lists))
        i += 1

    i = 0
    while(i <= 5):
        dylan.add(random.choice(lists))
        i += 1

    common = alice.intersection(bob, charlie, dylan)
    distinct = alice.union(bob, charlie, dylan)
    unique_alice = alice.difference(bob.union(charlie, dylan))
    unique_bob = bob.difference(alice.union(charlie, dylan))
    unique_charlie = charlie.difference(alice.union(bob, dylan))
    unique_dylan = dylan.difference(alice.union(bob, charlie))
    missing_alice = distinct - alice
    missing_bob = distinct - bob
    missing_charlie = distinct - charlie
    missing_dylan = distinct - dylan

    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")
    print(f"\nAll distinct achievement: {distinct}")
    print(f"\nCommon achievement: {common}")
    print(f"\nOnly Alice has: {unique_alice}")
    print(f"Only Bob has: {unique_bob}")
    print(f"Only Charlie: {unique_charlie}")
    print(f"Only Dylan has: {unique_dylan}")
    print(f"\nAlice is missing: {missing_alice}")
    print(f"Bob is missing; {missing_bob}")
    print(f"Charlie is missing: {missing_charlie}")
    print(f"Dylan is missing: {missing_dylan}")

if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    get_player_achievements()