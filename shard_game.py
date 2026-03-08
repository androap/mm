import random

class Room:
    def __init__(self):
        self.has_portal = random.random() < 0.1
        self.item = random.choice(
            ['Ancient Scroll', 'Energy Crystal', None, None, 'Quantum Chip', None, 'Shard Stone'])
        self.event = random.choice(
            [None, 'Glitch Encounter', 'NPC Sighting', 'Cosmic Storm', None, None])

    def describe(self):
        desc = []
        if self.item:
            desc.append(f"You see an item: {self.item}.")
        if self.event:
            desc.append(f"Event: {self.event}!")
        if self.has_portal:
            desc.append("There's a shimmering portal here. (Type: jump)")
        return " ".join(desc) if desc else "This room feels oddly empty."

class Shard:
    def __init__(self, size=5):
        self.size = size
        self.grid = [[Room() for _ in range(size)] for _ in range(size)]

    def in_bounds(self, x, y):
        return 0 <= x < self.size and 0 <= y < self.size

class Game:
    def __init__(self):
        self.shard_count = 0
        self.items = []
        self.score = 0
        self.new_shard()

    def new_shard(self):
        self.shard = Shard()
        self.x = random.randint(0, self.shard.size-1)
        self.y = random.randint(0, self.shard.size-1)
        self.shard_count += 1
        print(f"\n--- Welcome to Shard #{self.shard_count} ---")
        self.describe()

    def move(self, direction):
        dx, dy = {'north': (0,-1), 'south': (0,1), 'west': (-1,0), 'east': (1,0)}.get(direction, (0,0))
        nx, ny = self.x + dx, self.y + dy
        if self.shard.in_bounds(nx, ny):
            self.x, self.y = nx, ny
            self.describe()
        else:
            print("You hit the edge of the shard!")

    def describe(self):
        room = self.shard.grid[self.y][self.x]
        print(f"\nYou are at position ({self.x}, {self.y}) in Shard #{self.shard_count}")
        print(room.describe())

    def take(self):
        room = self.shard.grid[self.y][self.x]
        if room.item:
            self.items.append(room.item)
            self.score += random.randint(5, 20)
            print(f"You grabbed {room.item}! Score: {self.score}")
            room.item = None
        else:
            print("Nothing to take here.")

    def jump(self):
        room = self.shard.grid[self.y][self.x]
        if room.has_portal:
            print("You step into the portal and are whisked away...")
            self.new_shard()
        else:
            print("No portal here.")

    def help(self):
        print("\nCommands: north, south, east, west, take, jump, inventory, score, help, quit")

    def inventory(self):
        print(f"\nItems collected: {self.items if self.items else 'None yet.'}")

    def play(self):
        print("Welcome to World Shard Fun Game!")
        self.help()
        while True:
            cmd = input("> ").strip().lower()
            if cmd in ['north', 'south', 'east', 'west']:
                self.move(cmd)
            elif cmd == 'take':
                self.take()
            elif cmd == 'jump':
                self.jump()
            elif cmd == 'inventory':
                self.inventory()
            elif cmd == 'score':
                print(f"\nCurrent score: {self.score}")
            elif cmd == 'help':
                self.help()
            elif cmd == 'quit':
                print("Thanks for playing. Final score:", self.score)
                break
            else:
                print("Unknown command. Type 'help' for options.")

if __name__ == "__main__":
    Game().play()