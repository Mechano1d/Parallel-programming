import os
import random
import shutil
import string
import time
import multiprocessing


BASE_DIR = "generated_texts"


def generate_random_word():
    length = random.randint(3, 10)
    return ''.join(random.choices(string.ascii_lowercase, k=length))


def generate_text_file(path):
    words = [generate_random_word() for _ in range(random.randint(50, 200))]
    with open(path, "w") as f:
        f.write(" ".join(words))


def generate_structure(num_files=1000):
    if os.path.exists(BASE_DIR):
        shutil.rmtree(BASE_DIR)

    os.makedirs(BASE_DIR)

    for i in range(num_files):
        subdir = os.path.join(BASE_DIR, f"dir_{random.randint(1,20)}")
        os.makedirs(subdir, exist_ok=True)

        file_path = os.path.join(subdir, f"text_{i}.txt")
        generate_text_file(file_path)


def count_words_in_file(file_path):
    with open(file_path, "r") as f:
        return len(f.read().split())


def get_all_files(directory):
    files = []
    for root, dirs, filenames in os.walk(directory):
        for file in filenames:
            if file.endswith(".txt"):
                files.append(os.path.join(root, file))
    return files


def count_words_parallel(directory):

    files = get_all_files(directory)

    processes = multiprocessing.cpu_count()

    with multiprocessing.Pool(processes) as pool:
        results = pool.map(count_words_in_file, files)

    return sum(results)


if __name__ == "__main__":

    print("Generating files...")
    generate_structure(1000)

    print("Counting words...")
    start = time.perf_counter()

    total_words = count_words_parallel(BASE_DIR)

    end = time.perf_counter()

    print("Total words:", total_words)
    print(f"Processes used: {multiprocessing.cpu_count()}")
    print(f"Elapsed time: {end-start:.4f} seconds")