for i in range(99, 0, -1):
    if i > 1:
        print(f'{i} bottles of coke on the wall, {i} bottles of coke.')
        print(f'Take one down and pass it around, {i-1} {'bottles' if i-1 > 1 else 'bottle'} of coke on the wall.\n')
    else:
        print('1 bottle of coke on the wall, one bottle of coke.')
        print('Take one down and pass it around, no more bottles of coke on the wall.\n')
        print('No more bottles of coke on the wall, no more bottles of coke.')
        print('Go to the store and buy some more, 99 bottles of coke on the wall.')
