def solution(stones):
    total = 0
    last_color = None
    for stone in stones:
        if stone == last_color:
            total += 1
        else:
            last_color = stone

