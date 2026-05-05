# AI Code Error Analyzer Tool
# Objective: A tool that analyzes Python code as text to detect errors and suggest fixes without executing it.

def analyze_code(code):
    lines = code.split("\n")
    issues = []

    for i, line in enumerate(lines):
        print(i, line)
        line_stripped = line.strip()

    if (line_stripped.startswith("if") or
            line_stripped.startswith("for") or
            line_stripped.startswith("while")) and not line_stripped.endswith(":"):

        issues.append((i, "Missing ':' at end of statement",
                       "Add ':' at the end",
                       "Example: if x == 5:"))

    if "print" in line_stripped and "(" not in line_stripped:
        issues.append((i, "Invalid print syntax",
                       "Use parentheses with print",
                       "Example: print('hello')"))

    if "print(" in line_stripped and ")" in line_stripped:
        start = line_stripped.find("(")
        end = line_stripped.find(")")

        if start != -1 and end != -1 and end > start:
            inside = line_stripped[start+1:end].strip()

            if inside.isalpha():
                issues.append((i, f"Possible undefined variable '{inside}'",
                               "Define the variable before using it",
                               f"Example: {inside} = 10"))

    return issues


print("AI Code Analyzer Started\n")

while True:
    print("Enter your code (type 'done' or 'exit'):")

    code_lines = []

    while True:
        line = input()

        if line.lower() == "done":
            break

        if line.lower() == "exit":
            print("Thanks For Using")
            exit()

        code_lines.append(line)

    if not code_lines:
        print("No Code Entered")
        continue

    code = "\n".join(code_lines)

    result = analyze_code(code)

    if not result:
        print("\nNo obvious issues found (basic analysis)")
    else:
        print("\nIssues Detected:\n")
        for line_no, problem, fix, example in result:
            print(f"Line {line_no}: {problem}")
            print(f"Fix: {fix}")
            print(f"Example: {example}\n")
