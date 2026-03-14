f = open('myfile.txt', 'r')
i = 0

while True:
    line = f.readline()
    if not line:   # stop when file ends
        break

    i += 1
    parts = line.strip().split(',')  # strip newline and split by comma

    if len(parts) >= 3:
        m1, m2, m3 =int( parts[0]),int( parts[1]),int( parts[2])
        print(f"Marks of student {i} in Math is {2*m1}")
        print(f"Marks of student {i} in English is {2*m2}")
        print(f"Marks of student {i} in SST is {2*m3}")
        print()  # adds a blank line
    else:
        print(f"Line {i} doesn’t have enough data: {line.strip()}")

f.close()

 