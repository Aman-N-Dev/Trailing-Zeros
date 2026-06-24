def zeros(n):
    factorial = 1
    trailingZeros = 0
    for num in range(1,n+1):
        factorial *= num
    factorial = str(factorial)
    reversedFactorial = factorial[::-1]
    for num in reversedFactorial:
        if int(num) == 0:
            trailingZeros += 1
        else:
            break
    return trailingZeros


