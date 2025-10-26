def caching_fibonacci():
    # Створюємо порожній словник для кешу
    cache = {}
   
    def fibonacci(n:int):
        """
        Обчислює n-число Фібоначчі рекурсивно 
        """
        # Базові випадки: для n <= 0 повертаємо 0, для n == 1 повертаємо 1
        if n <= 0:
            return 0
        elif n == 1:
            return 1

        # Якщо значення вже є у кеші — повертаємо його
        if n in cache: 
            return cache[n]

        # Інакше обчислюємо рекурсивно і зберігаємо у кеш
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)

        # Повертаємо обчислене значення
        return cache[n]

    # Повертаємо внутрішню функцію 
    return fibonacci


if __name__ == "__main__":
    fib = caching_fibonacci()  # створюємо функцію Фібоначчі з кешем

    while True:
        n = int(input("Введіть номер числа Фібоначчі: "))
        print(f"Число Фібоначчі для {n} дорівнює {fib(n)}")

'''
    print(fib(10))  
    print(fib(12))  
''' 
