import random
from flask import Flask, request, render_template, session

app = Flask(__name__)
app.secret_key = '38yhfvcd43sx9ijnyh6t5r1qazxsd43e'

# ---------------------------------------------------------------------------
# Static problem bank. No Ollama / network call — everything is hardcoded.
# Add more problems to any difficulty list as you like; the shape must
# match what templates/index1.html expects.
# ---------------------------------------------------------------------------

PROBLEMS = {
    "easy": [
        {
            "title_en": "Sum of Digits",
            "title_kn": "ಅಂಕಿಗಳ ಮೊತ್ತ",
            "description_en": "Given a positive integer n, return the sum of its digits.",
            "description_kn": "ಧನಾತ್ಮಕ ಪೂರ್ಣಾಂಕ n ನೀಡಿದಾಗ, ಅದರ ಅಂಕಿಗಳ ಮೊತ್ತವನ್ನು ಹಿಂತಿರುಗಿಸಿ.",
            "examples_en": "Example 1:\nInput: 1234\nOutput: 10",
            "examples_kn": "ಉದಾಹರಣೆ 1:\nInput: 1234\nOutput: 10",
            "hints_en": [
                "You can repeatedly use % 10 to peel off the last digit.",
                "Use // 10 to remove the last digit after you've added it to the sum.",
                "Loop while n > 0, adding n % 10 to a running total each time.",
            ],
            "hints_kn": [
                "ಕೊನೆಯ ಅಂಕಿಯನ್ನು ಪಡೆಯಲು % 10 ಬಳಸಿ.",
                "ಮೊತ್ತಕ್ಕೆ ಸೇರಿಸಿದ ನಂತರ // 10 ಬಳಸಿ ಕೊನೆಯ ಅಂಕಿಯನ್ನು ತೆಗೆದುಹಾಕಿ.",
                "n > 0 ಇರುವವರೆಗೆ ಲೂಪ್ ಮಾಡಿ, ಪ್ರತಿ ಬಾರಿ n % 10 ಅನ್ನು ಮೊತ್ತಕ್ಕೆ ಸೇರಿಸಿ.",
            ],
            "solution_code": (
                "def solve(n):\n"
                "    total = 0\n"
                "    n = abs(n)\n"
                "    while n > 0:\n"
                "        total += n % 10\n"
                "        n //= 10\n"
                "    return total\n"
            ),
            "solution_explanation_en": "We repeatedly take the last digit with n % 10, "
                                        "add it to a running total, then remove it with "
                                        "integer division n // 10, stopping when n reaches 0.",
            "test_cases": [
                {"input": [1234], "expected": 10},
                {"input": [9], "expected": 9},
                {"input": [100], "expected": 1},
            ],
        },
        {
            "title_en": "Reverse a String",
            "title_kn": "ಸ್ಟ್ರಿಂಗ್ ಹಿಮ್ಮುಖಗೊಳಿಸಿ",
            "description_en": "Given a string s, return the string reversed, using a loop "
                               "(no slicing shortcuts like s[::-1]).",
            "description_kn": "ಸ್ಟ್ರಿಂಗ್ s ನೀಡಿದಾಗ, ಲೂಪ್ ಬಳಸಿ ಅದನ್ನು ಹಿಮ್ಮುಖಗೊಳಿಸಿ ಹಿಂತಿರುಗಿಸಿ.",
            "examples_en": "Example 1:\nInput: \"hello\"\nOutput: \"olleh\"",
            "examples_kn": "ಉದಾಹರಣೆ 1:\nInput: \"hello\"\nOutput: \"olleh\"",
            "hints_en": [
                "Start with an empty result string.",
                "Loop through the input characters one at a time.",
                "Prepend (or insert at the front of) each character to build the reverse.",
            ],
            "hints_kn": [
                "ಖಾಲಿ ಫಲಿತಾಂಶ ಸ್ಟ್ರಿಂಗ್‌ನಿಂದ ಪ್ರಾರಂಭಿಸಿ.",
                "ಇನ್‌ಪುಟ್ ಅಕ್ಷರಗಳ ಮೂಲಕ ಒಂದೊಂದಾಗಿ ಲೂಪ್ ಮಾಡಿ.",
                "ಪ್ರತಿ ಅಕ್ಷರವನ್ನು ಫಲಿತಾಂಶದ ಮುಂದೆ ಸೇರಿಸಿ.",
            ],
            "solution_code": (
                "def solve(s):\n"
                "    result = \"\"\n"
                "    for ch in s:\n"
                "        result = ch + result\n"
                "    return result\n"
            ),
            "solution_explanation_en": "We build the reversed string one character at a "
                                        "time by prepending each new character to the front "
                                        "of the result, so the last character processed ends "
                                        "up first.",
            "test_cases": [
                {"input": ["hello"], "expected": "olleh"},
                {"input": ["ab"], "expected": "ba"},
                {"input": ["a"], "expected": "a"},
            ],
        },
    ],
    "medium": [
        {
            "title_en": "Find the Second Largest",
            "title_kn": "ಎರಡನೇ ದೊಡ್ಡ ಸಂಖ್ಯೆ ಹುಡುಕಿ",
            "description_en": "Given a list of distinct integers, return the second largest "
                               "value without using sort() or max().",
            "description_kn": "ಪ್ರತ್ಯೇಕ ಪೂರ್ಣಾಂಕಗಳ ಪಟ್ಟಿ ನೀಡಿದಾಗ, sort() ಅಥವಾ max() ಬಳಸದೆ "
                               "ಎರಡನೇ ದೊಡ್ಡ ಮೌಲ್ಯವನ್ನು ಹಿಂತಿರುಗಿಸಿ.",
            "examples_en": "Example 1:\nInput: [3, 1, 4, 1, 5, 9]\nOutput: 5",
            "examples_kn": "ಉದಾಹರಣೆ 1:\nInput: [3, 1, 4, 1, 5, 9]\nOutput: 5",
            "hints_en": [
                "Track two variables: the largest so far and the second largest so far.",
                "For each number, decide whether it beats the largest, or just the second.",
                "Update both trackers as you loop through the list once.",
            ],
            "hints_kn": [
                "ಎರಡು ವೇರಿಯಬಲ್‌ಗಳನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡಿ: ಈವರೆಗಿನ ದೊಡ್ಡ ಮತ್ತು ಎರಡನೇ ದೊಡ್ಡ.",
                "ಪ್ರತಿ ಸಂಖ್ಯೆಗೆ, ಅದು ದೊಡ್ಡದನ್ನು ಮೀರಿಸುತ್ತದೆಯೇ ಅಥವಾ ಎರಡನೇಯದನ್ನು ಮಾತ್ರವೇ ಎಂದು ನಿರ್ಧರಿಸಿ.",
                "ಪಟ್ಟಿಯ ಮೂಲಕ ಒಮ್ಮೆ ಲೂಪ್ ಮಾಡುತ್ತಿರುವಾಗ ಎರಡೂ ಟ್ರ್ಯಾಕರ್‌ಗಳನ್ನು ನವೀಕರಿಸಿ.",
            ],
            "solution_code": (
                "def solve(nums):\n"
                "    largest = second = float('-inf')\n"
                "    for x in nums:\n"
                "        if x > largest:\n"
                "            second = largest\n"
                "            largest = x\n"
                "        elif x > second:\n"
                "            second = x\n"
                "    return second\n"
            ),
            "solution_explanation_en": "We scan the list once, keeping the current largest "
                                        "and second largest values seen so far. Whenever a "
                                        "new number beats the largest, the old largest slides "
                                        "down into second place.",
            "test_cases": [
                {"input": [[3, 1, 4, 1, 5, 9]], "expected": 5},
                {"input": [[10, 20]], "expected": 10},
                {"input": [[7, 7, 3]], "expected": 3},
            ],
        },
    ],
    "hard": [
        {
            "title_en": "Longest Run of Consecutive Ones",
            "title_kn": "ಸತತ ಒಂದುಗಳ ಉದ್ದದ ಸರಣಿ",
            "description_en": "Given a list of 0s and 1s, return the length of the longest "
                               "run of consecutive 1s.",
            "description_kn": "0 ಮತ್ತು 1 ಗಳ ಪಟ್ಟಿ ನೀಡಿದಾಗ, ಸತತ 1 ಗಳ ಉದ್ದದ ಸರಣಿಯ ಉದ್ದವನ್ನು "
                               "ಹಿಂತಿರುಗಿಸಿ.",
            "examples_en": "Example 1:\nInput: [1,1,0,1,1,1,0,1]\nOutput: 3",
            "examples_kn": "ಉದಾಹರಣೆ 1:\nInput: [1,1,0,1,1,1,0,1]\nOutput: 3",
            "hints_en": [
                "Keep a counter for the current run and a variable for the best run seen.",
                "Reset the current run counter to 0 whenever you hit a 0.",
                "Update the best-so-far value every time the current run grows.",
            ],
            "hints_kn": [
                "ಪ್ರಸ್ತುತ ಸರಣಿಗೆ ಒಂದು ಕೌಂಟರ್ ಮತ್ತು ಈವರೆಗಿನ ಅತ್ಯುತ್ತಮ ಸರಣಿಗೆ ಒಂದು ವೇರಿಯಬಲ್ ಇಟ್ಟುಕೊಳ್ಳಿ.",
                "0 ಸಿಕ್ಕಾಗಲೆಲ್ಲಾ ಪ್ರಸ್ತುತ ಸರಣಿ ಕೌಂಟರ್ ಅನ್ನು 0 ಗೆ ಮರುಹೊಂದಿಸಿ.",
                "ಪ್ರಸ್ತುತ ಸರಣಿ ಬೆಳೆದಾಗಲೆಲ್ಲಾ ಅತ್ಯುತ್ತಮ ಮೌಲ್ಯವನ್ನು ನವೀಕರಿಸಿ.",
            ],
            "solution_code": (
                "def solve(nums):\n"
                "    best = current = 0\n"
                "    for x in nums:\n"
                "        if x == 1:\n"
                "            current += 1\n"
                "            best = max(best, current)\n"
                "        else:\n"
                "            current = 0\n"
                "    return best\n"
            ),
            "solution_explanation_en": "We walk through the list once, growing a running "
                                        "counter every time we see a 1 and resetting it to 0 "
                                        "on any 0. The best value ever reached by that "
                                        "counter is the answer.",
            "test_cases": [
                {"input": [[1, 1, 0, 1, 1, 1, 0, 1]], "expected": 3},
                {"input": [[0, 0, 0]], "expected": 0},
                {"input": [[1, 1, 1, 1]], "expected": 4},
            ],
        },
    ],
}


def get_problem(difficulty):
    pool = PROBLEMS.get(difficulty, PROBLEMS["easy"])
    return random.choice(pool)


def run_tests(user_code, test_cases):
    results = []
    namespace = {}
    try:
        exec(user_code, namespace)
    except Exception as e:
        return [{"passed": False, "error": f"Code failed to run: {e}"}]

    solve = namespace.get("solve")
    if not solve:
        return [{"passed": False, "error": "No function named 'solve' was found."}]

    for i, tc in enumerate(test_cases, start=1):
        try:
            actual = solve(*tc["input"])
            passed = actual == tc["expected"]
            results.append({
                "test": i,
                "input": tc["input"],
                "expected": tc["expected"],
                "actual": actual,
                "passed": passed,
            })
        except Exception as e:
            results.append({"test": i, "passed": False, "error": str(e)})

    return results


@app.route("/", methods=["GET"])
def index():
    problem = session.get("problem")
    return render_template(
        "index1.html", problem=problem, results=None, user_code="",
        hint_count=session.get("hint_count", 0),
        show_solution=session.get("show_solution", False),
    )


@app.route("/generate", methods=["POST"])
def generate():
    difficulty = request.form.get("difficulty", "easy")
    problem = get_problem(difficulty)
    session["problem"] = problem
    session["hint_count"] = 0
    session["show_solution"] = False
    return render_template(
        "index1.html", problem=problem, results=None, user_code="",
        hint_count=0, show_solution=False,
    )


@app.route("/submit", methods=["POST"])
def submit():
    problem = session.get("problem")
    user_code = request.form.get("code", "")
    results = run_tests(user_code, problem["test_cases"]) if problem else []
    return render_template(
        "index1.html", problem=problem, results=results, user_code=user_code,
        hint_count=session.get("hint_count", 0),
        show_solution=session.get("show_solution", False),
    )


@app.route("/hint", methods=["POST"])
def hint():
    problem = session.get("problem")
    user_code = request.form.get("code", "")
    max_hints = len(problem.get("hints_en", [])) if problem else 0
    hint_count = session.get("hint_count", 0)
    if hint_count < max_hints:
        hint_count += 1
    session["hint_count"] = hint_count
    return render_template(
        "index1.html", problem=problem, results=None, user_code=user_code,
        hint_count=hint_count, show_solution=session.get("show_solution", False),
    )


@app.route("/reveal_solution", methods=["POST"])
def reveal_solution():
    problem = session.get("problem")
    user_code = request.form.get("code", "")
    session["show_solution"] = True
    return render_template(
        "index1.html", problem=problem, results=None, user_code=user_code,
        hint_count=session.get("hint_count", 0), show_solution=True,
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)