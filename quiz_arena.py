
import sqlite3
import random

# DATABASE CONNECTION
conn = sqlite3.connect("quiz_scores.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS leaderboard (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    player TEXT,
    score INTEGER,
    total INTEGER
)
""")

conn.commit()

# QUIZ QUESTIONS
questions = [
    {
        "level": "Beginner",
        "question": "Which SQL command retrieves data from a table?",
        "options": ["INSERT", "SELECT", "UPDATE", "DELETE"],
        "answer": "SELECT"
    },
    {
        "level": "Beginner",
        "question": "Which command removes a table?",
        "options": ["DROP", "SELECT", "INSERT", "ALTER"],
        "answer": "DROP"
    },
    {
        "level": "Beginner",
        "question": "Which clause filters records?",
        "options": ["ORDER BY", "GROUP BY", "WHERE", "JOIN"],
        "answer": "WHERE"
    },
    {
        "level": "Intermediate",
        "question": "Which function counts rows?",
        "options": ["SUM()", "COUNT()", "AVG()", "MAX()"],
        "answer": "COUNT()"
    },
    {
        "level": "Intermediate",
        "question": "Which JOIN returns matching records from both tables?",
        "options": ["LEFT JOIN", "RIGHT JOIN", "INNER JOIN", "FULL JOIN"],
        "answer": "INNER JOIN"
    },
    {
        "level": "Intermediate",
        "question": "Which clause groups similar records?",
        "options": ["WHERE", "GROUP BY", "ORDER BY", "LIMIT"],
        "answer": "GROUP BY"
    },
    {
        "level": "Advanced",
        "question": "Which SQL feature ranks rows within a partition?",
        "options": [
            "COUNT()",
            "ROW_NUMBER()",
            "DISTINCT",
            "HAVING"
        ],
        "answer": "ROW_NUMBER()"
    },
    {
        "level": "Advanced",
        "question": "What is a CTE introduced with?",
        "options": ["CREATE", "WITH", "TABLE", "VIEW"],
        "answer": "WITH"
    }
]

# GAME START
print("=" * 45)
print("             SQL QUIZ ARENA")
print("=" * 45)

player = input("\nEnter your name: ")

print("\nChoose your difficulty:")
print("1. Beginner")
print("2. Intermediate")
print("3. Advanced")

levels = {
    "1": "Beginner",
    "2": "Intermediate",
    "3": "Advanced"
}

choice = input("Enter your choice: ")

if choice not in levels:
    print("Invalid choice! Starting Beginner level.")
    level = "Beginner"
else:
    level = levels[choice]

selected_questions = [
    q for q in questions if q["level"] == level
]

random.shuffle(selected_questions)

score = 0

# QUIZ LOOP
for number, q in enumerate(selected_questions, start=1):

    print("\nQuestion", number)
    print(q["question"])

    for i, option in enumerate(q["options"], start=1):
        print(i, ".", option)

    try:
        answer = int(input("Your answer (1-4): "))

        if answer < 1 or answer > 4:
            print("Invalid option!")
            continue

        selected = q["options"][answer - 1]

        if selected == q["answer"]:
            print("Correct answer! +10 points")
            score += 10
        else:
            print("Incorrect!")
            print("Correct answer:", q["answer"])

    except ValueError:
        print("Please enter a number.")

# SAVE SCORE
total = len(selected_questions)

cursor.execute("""
INSERT INTO leaderboard (player, score, total)
VALUES (?, ?, ?)
""", (player, score, total))

conn.commit()

# RESULTS
print("\n" + "=" * 45)
print("               QUIZ RESULTS")
print("=" * 45)

print("Player:", player)
print("Level:", level)
print("Score:", score)
print("Total questions:", total)
print("Percentage:", round((score / (total * 10)) * 100, 2), "%")

# LEADERBOARD
print("\n       TOP PLAYERS")

cursor.execute("""
SELECT player, score, total
FROM leaderboard
ORDER BY score DESC
LIMIT 5
""")

for rank, result in enumerate(cursor.fetchall(), start=1):
    print(rank, result[0], "-", result[1], "/", result[2])

conn.close()

print("\nThanks for playing SQL Quiz Arena!")
