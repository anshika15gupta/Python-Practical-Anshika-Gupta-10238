# Name: Anshika Gupta | Roll No: RU-25-10238 | Unit: 1 | Question: 1.3
# Immutable Student Gradebook Analytics (nested tuples)

def grade(p):
    if p >= 90: return "A"
    if p >= 75: return "B"
    if p >= 60: return "C"
    if p >= 40: return "D"
    return "F"

n = int(input("Number of students: "))
data = ()
for _ in range(n):
    roll = int(input("Roll no: "))
    name = input("Name: ")
    marks = tuple(int(input(f"  Marks in subject {i+1} (0-100): ")) for i in range(4))
    data += ((roll, name, marks),)

results = ()
for roll, name, (m1, m2, m3, m4) in data:          # tuple unpacking
    total = m1 + m2 + m3 + m4
    pct = total / 4
    results += ((roll, name, total, pct, grade(pct), min(m1, m2, m3, m4) >= 40),)

print(f"\n{'Roll':<6}{'Name':<15}{'Total':<8}{'Percent':<10}{'Grade':<6}")
print("-" * 45)
for roll, name, total, pct, g, _ in results:
    print(f"{roll:<6}{name:<15}{total:<8}{pct:<10.2f}{g:<6}")

topper = max(results, key=lambda r: r[3])
lowest = min(results, key=lambda r: r[3])
print(f"\nTopper : {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest : {lowest[1]} ({lowest[3]:.2f}%)")

print("\nSubject-wise averages:")
for i in range(4):
    avg = sum(s[2][i] for s in data) / n
    print(f"  Subject {i+1}: {avg:.2f}")

print("Students passing all subjects:", sum(1 for r in results if r[5]))
ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
print("Ranked list:", ranked)
