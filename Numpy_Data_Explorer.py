import numpy as np
import time


def array_creation():
    print("\n--- Array Creation ---")

    arr1 = np.array([10, 20, 30, 40, 50])
    arr2 = np.array([[1, 2, 3],
                     [4, 5, 6]])

    zeros_arr = np.zeros((2, 3))
    ones_arr = np.ones((3, 3))
    range_arr = np.arange(1, 11)

    print("1D Array:", arr1)
    print("2D Array:\n", arr2)
    print("Zeros Array:\n", zeros_arr)
    print("Ones Array:\n", ones_arr)
    print("Range Array:", range_arr)

    return arr1, arr2, range_arr


def indexing_and_slicing(arr1, arr2):
    print("\n--- Indexing & Slicing ---")

    print("First element of arr1:", arr1[0])
    print("Slice of arr1 (index 1 to 3):", arr1[1:4])
    print("Element at row 0, column 1 of arr2:", arr2[0, 1])


def mathematical_operations(arr1):
    print("\n--- Mathematical Operations ---")

    print("Addition:", arr1 + 10)
    print("Multiplication:", arr1 * 2)
    print("Square:", arr1 ** 2)


def statistical_operations(arr1, arr2):
    print("\n--- Statistical & Axis-wise Operations ---")

    print("Mean:", np.mean(arr1))
    print("Sum:", np.sum(arr1))
    print("Maximum:", np.max(arr1))

    print("Column-wise Sum:", np.sum(arr2, axis=0))
    print("Row-wise Sum:", np.sum(arr2, axis=1))


def reshaping_and_broadcasting(range_arr):
    print("\n--- Reshaping & Broadcasting ---")

    reshaped_arr = range_arr.reshape(2, 5)
    print("Reshaped Array:\n", reshaped_arr)

    broadcasted_arr = reshaped_arr + 5
    print("Broadcasted Array (+5):\n", broadcasted_arr)

    return reshaped_arr


def save_and_load_array(arr):
    print("\n--- Save & Load NumPy Array ---")

    np.save("saved_array.npy", arr)
    loaded_arr = np.load("saved_array.npy")

    print("Array saved and loaded successfully.")
    print("Loaded Array:\n", loaded_arr)


def performance_comparison():
    print("\n--- Performance Comparison (Python List vs NumPy Array) ---")

    python_list = list(range(1_000_000))
    numpy_array = np.arange(1_000_000)

    start_time = time.time()
    python_list = [x * 2 for x in python_list]
    print("Python List Time:", time.time() - start_time)

    start_time = time.time()
    numpy_array = numpy_array * 2
    print("NumPy Array Time:", time.time() - start_time)


def main():
    print("===================================")
    print("       NumPy Data Explorer")
    print("===================================")

    arr1, arr2, range_arr = array_creation()
    indexing_and_slicing(arr1, arr2)
    mathematical_operations(arr1)
    statistical_operations(arr1, arr2)

    reshaped_arr = reshaping_and_broadcasting(range_arr)
    save_and_load_array(reshaped_arr)
    performance_comparison()

    print("\nProject Execution Completed Successfully!")


if __name__ == "__main__":
    main()
