start = int(input('enter the starting range  '))
end = int(input('enter the ending range   '))

squares = [n**2 for n in range(start, end + 1)]

even_squares = [s for s in squares if s % 2 == 0]

odd_squares = [s for s in squares if s % 2 != 0]

print('even squares:  ',even_squares)
print('odd squares:  ',odd_squares)