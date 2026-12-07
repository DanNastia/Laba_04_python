
def gcd_iterative(a,b):
    """
    Вычисляет наибольший общий делитель (НОД) двух целых чисел итеративно
    Использует алгоритм Евклида через цикл while (отрицательные числа 
    автоматически приводятся к их модулю,абсолютному значению)
    """

    if type(a) != int or type(b) != int:
        raise TypeError('Числа должны быть целыми')

    if a == 0 and b == 0:
        raise ValueError('НОД не определен для двух нулей')

    a, b = abs(a), abs(b)

    while b != 0:
        ostatok = a % b
        a = b
        b = ostatok 

    return a

def gcd_recursive(a, b):
    """
    Вычисляет наибольший общий делитель (НОД) двух целых чисел рекурсивно
    Использует рекурсивную реализацию алгоритма Евклида(отрицательные числа 
    автоматически приводятся к их модулю)
    """

    if type(a) != int or type(b) != int:
        raise TypeError('Числа должны быть целыми')

    if a == 0 and b == 0:
        raise ValueError('НОД не определен для двух нулей')
    
    if a < 0 or b < 0:
        a, b = abs(a), abs(b)

    if b == 0:
        return a

    return gcd_recursive(b, a % b)