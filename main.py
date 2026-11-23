
class Labirynt:
    borderX = 6
    borderY = 6
    # Inicjalizacja klasy
    def __init__(self, walls):

        for wall in walls:
            if wall is (0,5) or (5,0):
                walls.remove(wall)

        self.walls = walls
        self.formated_walls = []
        self._index = 0

        for x in range(self.borderY):
            self.formated_walls.append([])

        for wall in walls:
            self.formated_walls[wall[1]].append(wall[0])

        for row in self.formated_walls:
            row.sort()

        self.formated_walls = list(reversed(self.formated_walls))


    # Inicjalizacja do iterowania
    def __iter__(self):
        self._index = 0
        return self

    # Jedno przejście przez pętle
    def __next__(self):
        if self.walls:
            return
        else:
            raise StopIteration

    def draw_maze(self):
        complete_maze = ""
        for row in self.formated_walls:
            previous_space = -1
            display_row = ""
            for wall in row:
                if previous_space < 0:
                    for l in range(wall):
                        display_row += "."
                    display_row += "#"
                else:
                    for l in range((wall - previous_space) - 1):
                        display_row += "."
                    display_row += "#"
                previous_space = wall
            if not previous_space == 5:
                for l in range(5 - previous_space):
                    display_row += "."
            display_row += "\n"
            complete_maze += display_row
        complete_maze = complete_maze.replace(".", "S",1)
        complete_maze = complete_maze[:-1]
        print(complete_maze[:-1] + "K")
# Nadrzędny wątek

_Labirynt = Labirynt([(2,5),(2,4),(4,4),(0,3),(4,3),(2,2),(3,1),(4,1),(0,0)])
_Labirynt.draw_maze()