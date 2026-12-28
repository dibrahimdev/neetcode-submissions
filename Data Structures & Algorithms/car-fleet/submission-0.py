class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        cars = list(zip(position, speed))
        cars.sort(reverse = True)

        for pos, val in cars:
            time = (target - pos) / val
            if len(stack) == 0:
                stack.append([pos, val, time])
            elif time <= stack[-1][2]:
                pass
            else:
                stack.append([pos, val, time])
        

        return len(stack)
            
        