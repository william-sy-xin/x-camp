num = int(input())
step = 0
while num != 1:
    if num % 2 == 0:  # even #
        num = num // 2
    else:  # odd #
        num = 3 * num + 1
    step += 1
print(step)
