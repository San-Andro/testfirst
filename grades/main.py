from grades import calculate_average

if __name__ == "__main__":
    avg = calculate_average("grades.csv")
    print(f"Средний балл: {avg:.2f}")