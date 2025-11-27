import csv

def load_data(filename):
    with open(filename, 'r') as f:
        reader = csv.reader(f)
        data = list(reader)
    return data

def calculate_average(data, column_index):
    total = 0
    count = 0
    for row in data[1:]:
        try:
            total += float(row[column_index])
            count += 1
        except:
            pass
    return total / count if count > 0 else 0

def main():
    data = load_data('data/sales.csv')
    avg = calculate_average(data, 2)
    print(f"Average: {avg}")

if __name__ == "__main__":
    main()
