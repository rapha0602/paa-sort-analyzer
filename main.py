from algorithms.bubble_sort import bubble_sort
from algorithms.merge_sort import merge_sort
from algorithms.quick_sort import quick_sort
from utils.generator import generate_list
from utils.timer import measure_time

def main():
    size = int(input("Digite o tamanho da lista: "))
    arr = generate_list(size)

    print("\nComparação de Algoritmos:\n")

    print(f"Bubble Sort: {measure_time(bubble_sort, arr):.6f} segundos")
    print(f"Merge Sort:  {measure_time(merge_sort, arr):.6f} segundos")
    print(f"Quick Sort:  {measure_time(quick_sort, arr):.6f} segundos")

if __name__ == "__main__":
    main()
