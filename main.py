import sys
from typing import Any

# Klasa labirynt
class Labirynt:
    borderX = 6
    borderY = 6
    movement_table = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    # Inicjalizacja klasy
    def __init__(self, walls):

        for wall in walls:
            if wall == (0,5) or wall == (5,0):
                walls.remove(wall)

        self.walls = walls
        self.start_cell = (0, 5)
        self.display_matrix = []
        self._index = 0
        self.complete_route = []

        self.cycles = 0

    # Inicjalizacja do iterowania
    def __iter__(self):
        self._index = 0
        return self

    # Jedno przejście przez pętle
    def __next__(self):
            if len(self.complete_route) < self._index:
                raise StopIteration
            self._index += 1
            return self.complete_route[self._index]

    #Iterowanie sąsiadów ostatniej komórki w liście
    def neighbor(self, route, returning, route_directions):
        for x in range(4):
            #print("potential rotation " + str(x))
            #print("is call back?: " + str(returning))
            if route_directions[-1] > x and returning:
                #print("discard rotation: " + str(x))
                continue
            #print("phase 2 potential rotation: " + str(x))
            new_cell_x = route[-1][0] + self.movement_table[x][0]
            new_cell_y = route[-1][1] + self.movement_table[x][1]
            new_cell = (new_cell_x, new_cell_y, x+1)
            yield new_cell
        #else:
            #print("no movement")
    #Budowanie trasy i walidacja
    def attempt_movement(self, route, route_directions):
        #new_cell = self.neighbor(route)
        if route[-1] == (5, 0):
            print("ROUTE FOUND")
            yield route
            return

        self.cycles += 1
        if self.cycles > 600:
            print("Limit cyklów został osiągnięty zamykanie programu")
            sys.exit()

        returning = False
        potential_cell_direction: tuple[Any, Any, int]
        for potential_cell_direction in self.neighbor(route, returning, route_directions):
            potential_cell = (potential_cell_direction[0], potential_cell_direction[1])
            potential_direction = (potential_cell_direction[2])

            if potential_cell not in self.walls and potential_cell not in route and 0 <= potential_cell[0] < 6 and 0 <= potential_cell[1] < 6:
                route.append(potential_cell)
                route_directions.append(potential_direction)
                #self.draw_matrix(route)
                #print(str(route))
                #print("\n")
                yield from self.attempt_movement(route, route_directions)
                #print("return to older position, discard path: " + str(potential_cell))
                returning = True
                route.remove(potential_cell)
                route_directions.remove(route_directions[-1])
            #else:
                #print("refuse phase 2 potential cell")

    #Metoda iterające wszystkie możliwe wyniki
    def find_routes(self):
        route = [(self.start_cell[0],self.start_cell[1])]
        route_directions = [0]

        for new_route in self.attempt_movement(route, route_directions):
            if not new_route:
                print("Brak kolejnych tras")
                break
            route = new_route
            self.complete_route = route
            #self.draw_matrix(route)
            yield route

    # Wizualizacja labiryntu
    def draw_matrix(self, route):
        self.display_matrix = []

        for x in range(self.borderX*self.borderY):
            self.display_matrix.append(".")

        for wall in self.walls:
            self.display_matrix[(5-wall[0]) + wall[1] * 6] = "#"

        for track_cell in route:
            self.display_matrix[(5 - track_cell[0]) + track_cell[1] * 6] = "*"

        self.display_matrix[0] = "K"
        self.display_matrix[(self.borderX*self.borderY)-1] = "S"

        reverse_matrix = self.display_matrix[::-1]
        index = 0
        row = ""
        for x in reverse_matrix:
            row = row + x

            if (index+1) % 6 == 0 and index != 0:
                print(row)
                row = ""
            index += 1

# Iterator ograniczający wyniki
class OgraniczonyIterator:
    def __init__(self, iterator, limit):
        self.iterator = iterator
        self.limit = limit
        self.index = 0

    def __iter__(self):
        self.index = 0
        return self

    def __next__(self):
        if self.index <= self.limit - 1:
            self.index += 1
            try:
                return next(self.iterator)
            except StopIteration:
                print("Brak kolejnych tras")
                raise StopIteration
        else:
            raise StopIteration

# Nadrzędny wątek

_Labirynt = Labirynt([(2,5),(2,4),(4,4),(0,3),(4,3),(2,2),(3,1),(4,1),(0,0)])

# Zad 3
trasy = iter(_Labirynt.find_routes())

next(trasy)
next(trasy)
next(trasy)

for trasa in trasy:
    _Labirynt.draw_matrix(trasa)

# Wyjątek StopIteration
#for x in range(20):
    #next(trasy)


# Zad 4

#trasy = _Labirynt.find_routes()
#wybrane = OgraniczonyIterator(trasy, 30)
#for trasa in wybrane:
    #print(str(trasa))