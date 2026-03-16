import math
import random
import time
import multiprocessing
import tabulate

# 1. Calculating Pi

def generate_points_circle(iterations):
    circle_points = 0
    for i in range(iterations):
        point_x = random.random()
        point_y = random.random()
        if math.pow(point_x, 2) + math.pow(point_y, 2) <= 1:
            circle_points += 1
    return circle_points

def calculate_pi_parallel(iterations):

    processes = multiprocessing.cpu_count()
    with multiprocessing.Pool(processes) as pool:
        results = pool.map(generate_points_circle,
                           [iterations] * processes)

    circle_points = sum(results)
    pi_approx = 4 * circle_points / (iterations * processes)
    return pi_approx

# 2. Prime factorization

def factor_worker(args):
    n, start, end = args
    factors = []
    for i in range(start, end):
        if n % i == 0:
            factors.append(i)
            factors.append(n // i)
    return factors


def factorize_parallel(n):
    num_processes = multiprocessing.cpu_count()
    limit = int(math.sqrt(n)) + 1
    chunk = limit // num_processes

    tasks = []
    for i in range(num_processes):
        start = i * chunk + 2
        end = (i + 1) * chunk + 2
        tasks.append((n, start, end))

    with multiprocessing.Pool(num_processes) as pool:
        results = pool.map(factor_worker, tasks)

    factors = set()
    for r in results:
        factors.update(r)
    factors.update([1])
    factors.update([number])

    return sorted(factors)

#3. Finding primes

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def prime_worker(args):
    start, end = args
    primes = []
    for n in range(start, end):
        if is_prime(n):
            primes.append(n)
    return primes


def find_primes_parallel(start, end):
    num_processes = multiprocessing.cpu_count()
    chunk = (end - start) // num_processes

    tasks = []
    for i in range(num_processes):
        s = start + i * chunk
        e = start + (i + 1) * chunk
        tasks.append((s, e))

    with multiprocessing.Pool(num_processes) as pool:
        results = pool.map(prime_worker, tasks)

    primes = []
    for r in results:
        primes.extend(r)

    return primes



if __name__ == "__main__":

    print("1. Pi Calculation")
    iterations = int(input("Enter number of iterations: "))

    start_time = time.perf_counter()

    pi_approx = calculate_pi_parallel(iterations)

    end_time = time.perf_counter()
    elapsed_time_pi = end_time - start_time

    print(f"Resulting pi: {pi_approx}")
    print(f"Elapsed time: {elapsed_time_pi:.4f} seconds")

    #-------------------------------------------

    print("2. Prime Factorization")

    number = int(input("Enter number: "))

    start = time.perf_counter()

    factors = factorize_parallel(number)

    end = time.perf_counter()

    elapsed_time_fact = end_time - start_time

    print("Factors:", factors)
    print(f"Elapsed time: {elapsed_time_fact:.4f} seconds")

    # -------------------------------------------

    print("3. Primes in Range")

    start_range = int(input("Start of range: "))
    end_range = int(input("End of range: "))

    start_time = time.perf_counter()
    primes = find_primes_parallel(start_range, end_range)
    end_time = time.perf_counter()

    elapsed_time_prime = end_time - start_time

    print("Primes:", primes)
    print(f"Found {len(primes)} primes")
    print(f"Elapsed time: {elapsed_time_prime:.4f} seconds")

    labels = ["Pi Calculation", "Prime Factorization", "Primes in Range"]
    results = [round(elapsed_time_pi, 5), round(elapsed_time_fact, 5), round(elapsed_time_prime, 5)]
    print("Results:")
    print(tabulate.tabulate([labels, results]))

