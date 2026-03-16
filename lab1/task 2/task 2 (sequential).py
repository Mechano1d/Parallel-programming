import numpy as np
import time

size = 1000

# Generate matrix
matrix = np.random.rand(size, size)

start_time = time.perf_counter()

# Sequential transpose
transposed = matrix.T

end_time = time.perf_counter()

print("Sequential transpose completed")
print(f"Elapsed time: {end_time - start_time:.5f} seconds")