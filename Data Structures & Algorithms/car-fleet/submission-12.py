class Solution:




    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:


        pairs = sorted(zip(position, speed), reverse = True)

        position, speed = map(list, zip(*pairs))
        count = 1

        x_1= position[0]
        v_1 = speed[0]
        for i in range(1,len(position)):

            x_2 = position[i]
            v_2 = speed[i]

            t_1 = (target - x_1) / v_1
            t_2 = (target-x_2)/ v_2

            if t_2 <= t_1:
                continue
            else:
                count +=1 
                x_1, v_1 = x_2, v_2
        

        return count



        

    


        #speed = (Distance / time)

        #sort by position
        #calculate the time needed to reach the destination
        #if a further away car will reach the destination at the same time
        #or less. then it can join that fleet.

        #because they are sorted - if a car can't join the one one right it can't join a faster one














        