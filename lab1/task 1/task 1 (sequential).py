import math
import random
import time
import tabulate

# 1. Calculating Pi

def generate_points_circle(iterations):
    circle_points = 0
    for i in range(iterations):
        point_x = random.random()
        point_y = random.random()
        if point_x * point_x + point_y * point_y <= 1:
            circle_points += 1
    return circle_points


def calculate_pi_sequential(iterations):
    circle_points = generate_points_circle(iterations)
    pi_approx = 4 * circle_points / iterations
    return pi_approx

# 2. Prime factorization

def factorize_sequential(n):
    factors = set()
    limit = int(math.sqrt(n)) + 1

    for i in range(2, limit):
        if n % i == 0:
            factors.add(i)
            factors.add(n // i)

    factors.add(1)
    factors.add(n)

    return sorted(factors)

#3. Finding primes

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def find_primes_sequential(start, end):
    primes = []
    for n in range(start, end):
        if is_prime(n):
            primes.append(n)
    return primes


if __name__ == "__main__":

    print("1. Pi Calculation")
    iterations = int(input("Enter number of iterations: "))

    start_time = time.perf_counter()

    pi_approx = calculate_pi_sequential(iterations)

    end_time = time.perf_counter()
    elapsed_time_pi = end_time - start_time

    print(f"Resulting pi: {pi_approx}")
    print(f"Elapsed time: {elapsed_time_pi:.4f} seconds")

    # -------------------------------------------

    print("2. Prime Factorization")

    number = int(input("Enter number: "))

    start_time = time.perf_counter()

    factors = factorize_sequential(number)

    end_time = time.perf_counter()
    elapsed_time_fact = end_time - start_time

    print("Factors:", factors)
    print(f"Elapsed time: {elapsed_time_fact:.4f} seconds")

    # -------------------------------------------

    print("3. Primes in Range")

    start_range = int(input("Start of range: "))
    end_range = int(input("End of range: "))

    start_time = time.perf_counter()

    primes = find_primes_sequential(start_range, end_range)

    end_time = time.perf_counter()
    elapsed_time_prime = end_time - start_time

    print("Primes:", primes)
    print(f"Found {len(primes)} primes")
    print(f"Elapsed time: {elapsed_time_prime:.4f} seconds")

    labels = ["Pi Calculation", "Prime Factorization", "Primes in Range"]
    results = [round(elapsed_time_pi, 5), round(elapsed_time_fact, 5), round(elapsed_time_prime, 5)]
    print("Results:")
    print(tabulate.tabulate([labels, results]))
