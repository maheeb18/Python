grade_book = {
    "Amina": 85,
    "Boris": 92,
    "Carmen": 78,
    "Diego": 88,
    "Tariq": 95
}
total_score = 0
for score in grade_book.values():
    total_score += score
class_average = total_score / len(grade_book)
print(f"Class Average: {class_average}")
top_student = max(grade_book, key=grade_book.get)
lowest_student = min(grade_book, key=grade_book.get)
print(f"Top Student: {top_student} with a score of {grade_book[top_student]}")
print(f"Lowest Student: {lowest_student} with a score of {grade_book[lowest_student]}")
search_name = input("\nEnter a student's name to check their score: ").strip()
result = grade_book.get(search_name)
if result is not None:
    print(f"{search_name}'s score is: {result}")
else:
    print(f"{search_name} is not in the grade book.")