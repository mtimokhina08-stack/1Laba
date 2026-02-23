def main():
    try:
        n_input = int(input("Введите натуральное число N: "))
    except ValueError:
        print("Неверный формат!")
        exit()

    if n_input <= 0:
        print("Число должно быть натуральным!")
        exit()

    sequence, peak = final_sequence(n_input)

    print(" -> ".join(map(str, sequence)))
    print(f"Элементов: {len(sequence)}, Пик: {peak}")

def final_sequence(n):
    sequence = [n]
    current = n
    peak = n

    while current != 1:
        if current % 2 == 0:
            current = current // 2
        else:
            current = current * 3 + 1

        sequence.append(current)

        if current > peak:
            peak = current
    return sequence, peak

main()