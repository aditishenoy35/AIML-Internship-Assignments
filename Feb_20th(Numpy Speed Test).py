import time
import numpy as np

size = 1_000_000

start = time.time()
py_list = [i for i in range(size)]
py_result = [x * 2 for x in py_list]
python_time = time.time() - start

start = time.time()
np_array = np.arange(size)
np_result = np_array * 2
numpy_time = time.time() - start

print("Python Time:", python_time)
print("NumPy Time:", numpy_time)
