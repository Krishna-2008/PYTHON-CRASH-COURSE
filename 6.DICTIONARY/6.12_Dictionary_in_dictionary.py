# Dictionar inside a dictionary
students = {
    "krishna" : {
        "math" : "66",
        "hindi" : "55",
        "english" : "44"
    },
    "isha" : {
        "math" : "44",
        "hindi" : "55",
        "english" : "66"
    }
}
for student,marks in students.items():
    print(f"student : {student}")
    math_mark = marks["math"]
    print(math_mark)