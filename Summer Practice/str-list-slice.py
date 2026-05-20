data = 'a b c d '
print('Original    :', data)
print('Length', len(data))
print()

parts = data.split()
print('After split :', parts)
print('Slice       :', data[0:5])
print('Skipping    :', data[:5:2])
print('Split slice :', parts[0:len(parts)-1])  # Don't need '0' parameter
print('Backwards   :', parts[::-1])
print()

print('Joined      :', ' '.join(parts[::]))  # Don't need semicolons
print('Length', len(' '.join(parts)))
print("Index of 'a':", ' '.join(parts).find('a'))
print("Last char   :", ' '.join(parts)[-1])  # String as list
print()


list = ['A', 'B', 'C', 'D']
list.insert(4, list[0])
list.append('Y')
list[0] = 'X'
print('Other list  :', list)
print()

print('For looping :')
for letter in data:
    print(letter.upper())
for part in parts:
    print(part.upper())
print()
for x in range(2, 11, 2):
    print(x)
print()
