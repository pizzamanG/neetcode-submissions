class CountSquares:

    def __init__(self):
        self.points = {}
        

    def add(self, point: List[int]) -> None:

        self.points.setdefault( (point[0],point[1]),0)
        self.points[ (point[0],point[1])] += 1

    def count(self, point: List[int]) -> int:

        total = 0 

        x, y = point
        for (a,b), count in self.points.items():

            if abs(x -a) == abs(y -b) and (x!= a):

                p1 = (x,b)
                p2 = (a, y)

                if (p1 in self.points) and (p2 in self.points):
                    d = self.points

                    total +=  d[p1] * d[p2] * count
        return total

               



      



        