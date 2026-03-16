import numpy as np
import multiprocessing
import time


def transpose_chunk(chunk):
    return chunk.T


if __name__ == "__main__":

    size = 1000

    # Generate matrix
    matrix = np.random.rand(size, size)

    processes = multiprocessing.cpu_count()

    # Split matrix into chunks
    chunks = np.array_split(matrix, processes)

    start_time = time.perf_counter()

    with multiprocessing.Pool(processes) as pool:
        results = pool.map(transpose_chunk, chunks)

    # Combine results
    transposed = np.concatenate(results, axis=1)

    end_time = time.perf_counter()

    print("Parallel transpose completed")
    print(f"Processes used: {processes}")
    print(f"Elapsed time: {end_time - start_time:.5f} seconds")