import ast
import math
import operator
import os
import random
from collections import Counter
from pathlib import Path

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"

# Safe AST arithmetic evaluator (replaces raw eval() in calculator.py for web safety)
_BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
_UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def safe_eval_expr(expr: str):
    if len(expr) > 120:
        raise ValueError("Expression is too long (max 120 characters).")
    tree = ast.parse(expr, mode="eval")

    def _eval(node):
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _BIN_OPS:
            left = _eval(node.left)
            right = _eval(node.right)
            if isinstance(node.op, ast.Pow) and abs(right) > 100:
                raise ValueError("Exponent too large.")
            return _BIN_OPS[type(node.op)](left, right)
        if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPS:
            return _UNARY_OPS[type(node.op)](_eval(node.operand))
        raise ValueError("Only numbers and arithmetic operators (+, -, *, /, //, %, **) are supported.")

    return _eval(tree)


def run_bubble_sort_trace(nums):
    arr = list(nums)
    steps = [f"Step 1: {arr} (Starting position)"]
    for i in range(len(arr)):
        if i == 0:
            continue
        if arr[i - 1] > arr[i]:
            back = arr.pop(i)
            arr.insert(i - 1, back)
            steps.append(f"Step {i + 1}: {arr} (Swapped index {i - 1} and {i})")
        else:
            steps.append(f"Step {i + 1}: {arr} (Nothing)")
    steps.append("Big O notation is n^2")
    return {"sorted": arr, "steps": steps}


def run_selection_sort_trace(nums):
    selection = list(nums)
    final_sorted = []
    steps = [f"Step 1: {selection} (Starting position)"]
    for i in range(len(selection)):
        smallest = min(selection)
        final_sorted.append(smallest)
        selection.remove(smallest)
        steps.append(f"Step {i + 2}: sorted={final_sorted} remaining={selection} (Smallest value placed at index {i})")
    steps.append("The big O notation is n^2")
    return {"sorted": final_sorted, "steps": steps}


def run_add_big(first_num, second_num):
    a = list(first_num)[::-1]
    b = list(second_num)[::-1]
    if len(a) < len(b):
        a.extend([0] * (len(b) - len(a)))
    elif len(b) < len(a):
        b.extend([0] * (len(a) - len(b)))
    answer = []
    carry = False
    for idx in range(len(a)):
        total = a[idx] + b[idx] + (1 if carry else 0)
        if total > 9:
            total -= 10
            carry = True
        else:
            carry = False
        answer.append(total)
    if carry:
        answer.append(1)
    result = answer[::-1]
    return {"digits": result, "value": "".join(str(d) for d in result)}


def run_longest_streak(text: str):
    chars = list(text)
    if not chars:
        return {"highest_frequency": 0, "character": None}
    highest = 0
    best_char = chars[0]
    for a in range(len(chars) - 1):
        count = 1
        for b in range(a + 1, len(chars)):
            if chars[a] == chars[b]:
                count += 1
                if highest < count:
                    highest = count
                    best_char = chars[a]
    if len(chars) == 1:
        highest = 1
    return {"highest_frequency": highest, "character": best_char}


def generate_turtle_strokes():
    # Mirrors japanese_character.py exact turtle heading/coordinates in SVG space
    def step_forward(x, y, heading_deg, dist):
        rad = math.radians(heading_deg)
        return x + dist * math.cos(rad), y + dist * math.sin(rad)

    strokes = []

    # Left stroke (left_side)
    x, y, h = -60.0, 120.0, 0.0
    pts_left = [(x, y)]
    h -= 90.0
    x, y = step_forward(x, y, h, 140.0)
    pts_left.append((x, y))
    for _ in range(10):
        h -= 5.0
        x, y = step_forward(x, y, h, 10.0)
        pts_left.append((x, y))
    strokes.append(pts_left)

    # Right stroke (right_side): turtle keeps heading h from left_side!
    x, y = 40.0, 120.0
    pts_right = [(x, y)]
    h += 50.0
    x, y = step_forward(x, y, h, 200.0)
    pts_right.append((x, y))
    h += 90.0
    x, y = step_forward(x, y, h, 10.0)
    pts_right.append((x, y))
    for _ in range(12):
        h += 6.0
        x, y = step_forward(x, y, h, 11.0)
        pts_right.append((x, y))
    strokes.append(pts_right)

    # Convert turtle Y-up to SVG Y-down inside viewBox "-120 -160 280 320"
    svg_paths = []
    for pts in strokes:
        cmds = [f"M {pts[0][0]:.2f} {-pts[0][1]:.2f}"]
        for px, py in pts[1:]:
            cmds.append(f"L {px:.2f} {-py:.2f}")
        svg_paths.append(" ".join(cmds))
    return svg_paths


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/run/bubble_sort", methods=["POST"])
def api_bubble_sort():
    payload = request.get_json(silent=True) or {}
    raw = str(payload.get("numbers", "7, 5, 3, 9, 2"))
    try:
        nums = [int(x.strip()) for x in raw.split(",") if x.strip()]
        if not nums or len(nums) > 30:
            raise ValueError("Provide between 1 and 30 integers.")
        return jsonify(run_bubble_sort_trace(nums))
    except Exception as exc:
        return jsonify({"error": str(exc)}), 400


@app.route("/api/run/selection_sort", methods=["POST"])
def api_selection_sort():
    payload = request.get_json(silent=True) or {}
    raw = str(payload.get("numbers", "7, 5, 3, 9, 2"))
    try:
        nums = [int(x.strip()) for x in raw.split(",") if x.strip()]
        if not nums or len(nums) > 30:
            raise ValueError("Provide between 1 and 30 integers.")
        return jsonify(run_selection_sort_trace(nums))
    except Exception as exc:
        return jsonify({"error": str(exc)}), 400


@app.route("/api/run/calculator", methods=["POST"])
def api_calculator():
    payload = request.get_json(silent=True) or {}
    expr = str(payload.get("expression", "")).strip()
    if not expr:
        return jsonify({"error": "Expression is required."}), 400
    try:
        return jsonify({"expression": expr, "result": safe_eval_expr(expr)})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 400


@app.route("/api/run/clock", methods=["POST"])
def api_clock():
    payload = request.get_json(silent=True) or {}
    time_str = str(payload.get("time", "23:59:55")).strip()
    ticks = min(max(int(payload.get("ticks", 10)), 1), 60)
    try:
        parts = [int(p) for p in time_str.split(":")]
        if len(parts) != 3:
            raise ValueError("Format must be HH:MM:SS")
        h, m, s = parts
        if not (0 <= h < 24 and 0 <= m < 60 and 0 <= s < 60):
            raise ValueError("Hours 0-23, minutes 0-59, seconds 0-59 required.")
        frames = []
        for _ in range(ticks):
            frames.append(f"{h:02d}:{m:02d}:{s:02d}")
            s += 1
            if s == 60:
                s = 0
                m += 1
                if m == 60:
                    m = 0
                    h = (h + 1) % 24
        return jsonify({"frames": frames})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 400


@app.route("/api/run/japanese_character", methods=["POST"])
def api_japanese_character():
    return jsonify({"character": "い (Hiragana 'i')", "paths": generate_turtle_strokes()})


@app.route("/api/run/list_add", methods=["POST"])
def api_list_add():
    payload = request.get_json(silent=True) or {}
    a_str = str(payload.get("first", "824555")).strip()
    b_str = str(payload.get("second", "456555")).strip()
    if not a_str.isdigit() or not b_str.isdigit():
        return jsonify({"error": "Enter positive digit strings only."}), 400
    first = [int(ch) for ch in a_str]
    second = [int(ch) for ch in b_str]
    res = run_add_big(first, second)
    res["first_list"] = first
    res["second_list"] = second
    return jsonify(res)


@app.route("/api/run/longest_streak", methods=["POST"])
def api_longest_streak():
    payload = request.get_json(silent=True) or {}
    text = str(payload.get("text", "1111111283747588"))
    return jsonify(run_longest_streak(text))


@app.route("/api/run/password_generator", methods=["POST"])
def api_password_generator():
    payload = request.get_json(silent=True) or {}
    letters = list("abcdefghijlmnopqrstuvwxyz")
    numbers = list("0123456789")
    specials = list("!@#$%&")
    pool = letters + numbers + specials
    try:
        length = int(payload.get("length", 12))
        if not (1 <= length <= len(pool)):
            raise ValueError(f"Length must be between 1 and {len(pool)}.")
        password = "".join(random.sample(pool, length))
        return jsonify({"password": password, "length": length})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 400


@app.route("/api/run/phone_number", methods=["POST"])
def api_phone_number():
    payload = request.get_json(silent=True) or {}
    phone = str(payload.get("phone", "2345")).strip()
    if not phone or not phone.isdigit() or len(phone) > 8:
        return jsonify({"error": "Enter 1 to 8 digits (digits 2-9)."}), 400
    if "0" in phone or "1" in phone:
        return jsonify({"error": "Invalid phone number for words (0 and 1 have no letters)."}), 400
    number_letters = [
        ["0"], ["1"], ["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"],
        ["J", "K", "L"], ["M", "N", "O"], ["P", "Q", "R", "S"], ["T", "U", "V"], ["W", "X", "Y", "Z"],
    ]
    total_count = 1
    for ch in phone:
        total_count *= len(number_letters[int(ch)])

    # Generate up to 200 combinations safely so 8-digit inputs stay instant over HTTP
    results = []

    def backtrack(idx, current):
        if len(results) >= 200:
            return
        if idx == len(phone):
            results.append(current)
            return
        for letter in number_letters[int(phone[idx])]:
            backtrack(idx + 1, current + letter)

    backtrack(0, "")
    return jsonify({"total_combinations": total_count, "preview_count": len(results), "combinations": results})


@app.route("/api/run/shuffled_quiz", methods=["POST"])
def api_shuffled_quiz():
    quiz_path = DATA_DIR / "quiz.csv"
    lines = [ln.strip() for ln in quiz_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    questions = []
    for i in range(0, len(lines), 5):
        block = lines[i : i + 5]
        if len(block) == 5:
            prompt = block[0]
            correct = block[1]
            options = block[1:]
            random.shuffle(options)
            questions.append({"question": prompt, "options": options, "answer": correct})
    random.shuffle(questions)
    return jsonify({"questions": questions})


@app.route("/api/run/vowel_counter", methods=["POST"])
def api_vowel_counter():
    payload = request.get_json(silent=True) or {}
    word = str(payload.get("word", ""))
    vowels = {"a", "e", "i", "o", "u"}
    count = sum(1 for ch in word.lower() if ch in vowels)
    return jsonify({"word": word, "vowel_count": count})


@app.route("/api/run/word_freq", methods=["POST"])
def api_word_freq():
    payload = request.get_json(silent=True) or {}
    custom_text = str(payload.get("text", "")).strip()
    if not custom_text:
        custom_text = (DATA_DIR / "sample_book.txt").read_text(encoding="utf-8")
    stop_words = set((DATA_DIR / "stop_words_english.txt").read_text(encoding="utf-8").split())
    punct = '''!()-[]{};:'"\\,<>./?@#$%^&*_~“‘'''
    cleaned = "".join(ch.lower() if ch.isalpha() else (" " if ch in punct or ch == "\n" else ch) for ch in custom_text)
    words = [w for w in cleaned.split() if w and w not in stop_words]
    top = Counter(words).most_common(10)
    return jsonify({"top_words": [{"word": w, "count": c} for w, c in top], "total_filtered_words": len(words)})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
