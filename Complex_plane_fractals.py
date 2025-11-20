import time
import os
resolution = 76
board = []

for i in range(resolution):
    board.append([])
    for j in range(resolution):
        board[i].append(" ")
def print_board():
    for i in range(resolution):
        print(*board[i])
def complex_coordinates(i, j, width, center: list):
    x = (width * (i - resolution / 2) / resolution) + center[0]
    y = (width * (resolution / 2 - j) / resolution) - center[1]
    return x + y*1j

def rgbtext(text, r, g, b):
    return f"\033[38;2;{r};{g};{b}m{text}\033[0m"

iterations = 20

def make_mandelbrot_set(zoom, center):
    def mandel_complex_coordinates(i, j, z):
        return complex_coordinates(i, j, z, center)
    
    def mandelbrot_check(c, z, count):
        if count > 0:
            z2 = z**2 + c
            if abs(z) > 2:
                return count
            return mandelbrot_check(c, z2, count - 1)
        return iterations
    
    for i in range(resolution):
        for j in range(resolution):
            value = (255 - int(((mandelbrot_check(mandel_complex_coordinates(i, j, zoom), 0, iterations) / iterations) * 255) // 1))
            if value == 0:
                board[j][i] = ' '
            else:
                board[j][i] = rgbtext('■', value, int(value/2), value)
    print_board()

def make_julia_set(c):
    def julia_complex_coordinates(i, j):
        return complex_coordinates(i, j, 3, [0, 0])
    
    def julia_check(a, count):
        if count > 0:
            a2 = a*a + c
            if abs(a) > 2:
                return count
            return julia_check(a2, count - 1)
        return iterations
    
    for i in range(resolution):
        for j in range(resolution):
            value = (255 - int(((julia_check(julia_complex_coordinates(i, j), iterations) / iterations) * 255) // 1))
            if value == 0:
                board[j][i] = ' '
            else:
                board[j][i] = rgbtext('■', value, 0, value)
    os.system('clear')
    print_board()

def make_burning_ship():
    def burning_complex_coordinates(i, j):
        return complex_coordinates(i, j, 4, [-.5, 0.0])
    
    def ship_check(c, z, count):
        if count > 0:
            z2 = (abs(z.real) + abs(z.imag)*1j)**2 + c
            if abs(z) > 1000:
                return count
            return ship_check(c, z2, count - 1)
        return iterations
    
    for i in range(resolution):
        for j in range(resolution):
            value = (255 - int(((ship_check(burning_complex_coordinates(i, j), -0.25+0.5j, iterations) / iterations) * 255) // 1))
            if value == 0:
                board[resolution -1- j][i] = ' '
            else:
                board[resolution -1- j][i] = rgbtext('■', value, 0, value)
            
                
    print_board()

"""make_burning_ship()"""


for i in range(1,100):
    iterations = 20 + int(4*i/5)
    zoom = 4 * 0.93**i
    os.system('clear')
    make_mandelbrot_set(zoom, [-1.78, 0])
    time.sleep(0.06)

"""
for a in range(500):
    make_julia_set(-1 + a/400 - 0.3j + 1.1*(a/400)*1j)"""