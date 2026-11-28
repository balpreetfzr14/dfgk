def read_whole_number(prompt):
    try:
        text = input(prompt).strip()
    except EOFError:
        return None
    if text == '':
        return None
    if not text.isdecimal() or len(text) > 1000:
        print('type a whole number and only 1000 digits')
        return None
    return int(text)
def is_armstrong(n):
    d = len(str(n))
    total = 0
    steps = 0
    temp = n
    while temp > 0:
        digit = temp% 10
        total = total+digit ** d
        temp = temp//10
        steps = steps+1
    return total ==n,steps
for n in [0,1,9,10,153,154,370,371,407,1000,9474,9475,9926315,9926314]:
    ok , steps = is_armstrong(n)
    if ok:
        print(f'{n:>5} is an armstrong number with {steps} steps')
    else:
        print(f'{n:>5} is not an armstrong number with {steps} steps')
print()
n = read_whole_number("type a whole number to check (or press enter to finish)")
if n is None:
    print('no number checked')
else:
    ok , steps = is_armstrong(n)
    print(n, ' is an armstrong number', ok,'digit steps = ', steps)