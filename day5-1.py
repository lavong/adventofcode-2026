from collections import deque

with open('day5.txt') as f:
    input = f.read().strip()
    buttons = list(map(lambda l: l[1:-1], input.split(' ')))

    def press(x, button):
        if button.startswith('/'):
            val = x // int(button[1:])
        elif button.startswith('*'):
            val = x * int(button[1:])
        elif button == 'oct':
            val = int(oct(x)[2:])
        elif '->' in button:
            val = int(str(x).replace(button[0], button[-1]))
        elif button == 'bksp':
            val = x // 10
        else:
            val = x * 10 + int(button)
        return val

    queue = deque()
    queue.append((0, 0))
    numbers = set()
    while queue:
        d, x = queue.popleft()
        numbers.add(x)
        if d < 3:
            for button in buttons:
                queue.append((d + 1, press(x, button)))
    print(sum(numbers))
