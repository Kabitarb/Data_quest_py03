import math


def f():
    f.x += 1
    return f.x


f.x = 0 #type: ignore


def get_player_pos() -> float:
    while True:
        try:
            i = 0
            words = ""
            coordinates: tuple[float, ...] = ()
            sets = input("Enter new coordinates as floats in format 'x,y,z': ")
            while (i < len(sets)):
                if (sets[i] != ","):
                    words += sets[i]
                else:
                    num = float(words)
                    coordinates = coordinates + (num, )
                    words = ""
                i += 1

            if words:
                num = float(words)
                coordinates = coordinates + (num, )

            if len(coordinates) == 3:
                distance = math.sqrt(
                    (coordinates[0] - 0)**2 + (coordinates[1] - 0)**2
                    + (coordinates[2] - 0)**2)
                count = f()
                if (count == 1):
                    print("Got a first tuple: ", coordinates)
                    print(f"It includes: X={coordinates[0]}, "
                          f"Y={coordinates[1]}, Z={coordinates[2]}\n"
                          f"Distance to center: {round(distance, 4)}")
                    return distance
                elif (count == 2):
                    return distance
            else:
                print("Invalid syntax")

        except ValueError as e:
            if "," not in sets:
                print("Invalid syntax")
            else:
                print(f"Error on parameter '{words}': {e}")


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    first = get_player_pos()
    print("\nGet a second set of coordinates")
    second = get_player_pos()
    print(
        f"Distance between the 2 sets of coordinates: "
        f"{round(second - first, 4)}")
