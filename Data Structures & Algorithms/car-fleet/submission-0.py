class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        car_speed = [(p, s) for p, s in zip(position, speed)]
        car_speed.sort(reverse=True)
        print(car_speed)
        stack = list()
        stack.append(car_speed[0])
        for pos, speed in car_speed:
            # stack.append((target-pos)/speed)
            # if len(stack) >= 2 and stack[-1] <= stack[-2]:
            #     stack.pop()
            if (target-pos)/speed > (target - stack[-1][0])/stack[-1][1]:
                print("Dhukse")
                stack.append((pos, speed))
        
        return len(stack)
