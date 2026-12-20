# Name: Your Name | Roll No: Your RollNo | Unit: 1 | Question: 1.3
# Immutable Student Gradebook Analytics (tuples)

def grade(p):
    if p >= 90: return "A"
    if p >= 75: return "B"
    if p >= 60: return "C"
    if p >= 40: return "D"
    return "F"


n = int(input("Number of students: "))
students = ()
for i in range(n):
    roll = int(input(f"\nStudent {i+1} roll no: "))
    name = input("Name: ")
    marks = tuple(float(input(f"  Marks in subject {j+1} (out of 100): ")) for j in range(4))
    students += ((roll, name, marks),)      # nested tuple of tuples

results = ()
for roll, name, (m1, m2, m3, m4) in students:   # tuple unpacking
    total = m1 + m2 + m3 + m4
    pct = total / 4
    passed_all = all(m >= 40 for m in (m1, m2, m3, m4))
    results += ((roll, name, total, pct, grade(pct), passed_all),)

print("\n" + "-" * 62)
print(f"{'Roll':<6}{'Name':<15}{'Total':>8}{'Percent':>10}{'Grade':>7}{'AllPass':>9}")
print("-" * 62)
for roll, name, total, pct, g, ok in results:
    print(f"{roll:<6}{name:<15}{total:>8.1f}{pct:>9.2f}%{g:>7}{'Yes' if ok else 'No':>9}")

topper = max(results, key=lambda r: r[3])
lowest = min(results, key=lambda r: r[3])
print(f"\nClass topper    : {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest scorer   : {lowest[1]} ({lowest[3]:.2f}%)")
for j in range(4):
    avg = sum(s[2][j] for s in students) / n
    print(f"Subject {j+1} average: {avg:.2f}")
print(f"Passed all subjects: {sum(r[5] for r in results)} of {n}")
ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
print("Ranked names    :", ranked)
