class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)

        if not cars:
            return 0
        
        stack = [cars[0]]

        def calculate(prev_car: int, curr_car: int) -> bool:
            prev_pos, prev_speed = prev_car
            prev_road = target - prev_pos
            curr_pos, curr_speed = curr_car
            curr_road = target - curr_pos

            prev_time = prev_road / prev_speed
            curr_time = curr_road / curr_speed

            return curr_time > prev_time


        for car in cars[1:]:
            if calculate(stack[-1], car):
                stack.append(car)

        return len(stack)