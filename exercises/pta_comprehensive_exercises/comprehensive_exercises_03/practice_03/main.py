import sys
from collections import Counter

def main():

    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    cities = []
    

    idx = 1
    for _ in range(n):
        cities.append(input_data[idx])
        cities.append(input_data[idx + 1])
        idx += 2
    

    counts = Counter(cities)

    unique_cities = sorted(counts.keys())
    

    print(len(unique_cities))
    

    for city in unique_cities:
        print(city)

    max_count = max(counts.values())
    

    max_cities = sorted([city for city, count in counts.items() if count == max_count])
    

    print(" ".join(max_cities))

if __name__ == "__main__":
    main()