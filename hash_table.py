"""
    Week 3 Assignment
    Sachin Karki
    Satish Penmatsa
    2025 Fall - Algorithms and Data Structures (MSCS-532-M80) - Full Term
    University of the Cumberland – Kentucky
"""

# Test Has Table
table_size = 5
hash_table = [[] for _ in range(table_size)]

def hash_func(key):
    return hash(key) % table_size

def insert(key, value):
    i = hash_func(key)
    bucket = hash_table[i]
    for j, (k, v) in enumerate(bucket):
        if k == key:
            bucket[j] = (key, value)
            return
    bucket.append((key, value))

def search(key):
    i = hash_func(key)
    for k, v in hash_table[i]:
        if k == key:
            return v
    return None

def delete(key):
    i = hash_func(key)
    bucket = hash_table[i]
    for j, (k, v) in enumerate(bucket):
        if k == key:
            del bucket[j]
            return

# Example usage
insert("car", 5)
insert("bike", 8)
insert("train", 12)
insert("plane", 15)

for i, bucket in enumerate(hash_table):
    print(i, ":", bucket)

print("\nSearch for 'car':", search("car"))
delete("bike")
print("\nAfter deleting 'bike':")
for i, bucket in enumerate(hash_table):
    print(i, ":", bucket)