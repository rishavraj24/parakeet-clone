def detect_question(text: str) -> str:
    """
    Detects and returns FULL PASSAGE + QUESTION.
    Designed for exam / PSU / UPSC / CAT / passage-based questions.
    """

    if not text or len(text.strip()) < 30:
        return ""

    # Normalize
    lines = [l.strip() for l in text.splitlines() if len(l.strip()) > 10]

    if len(lines) == 0:
        return ""

    question_keywords = [
        "which company",
        "which organisation",
        "which organization",
        "which of the following",
        "identify",
        "what is",
        "who is",
        "name the",
        "find the",
        "determine",
    ]

    question_index = -1

    for i, line in enumerate(lines):
        lower = line.lower()
        for q in question_keywords:
            if q in lower and lower.endswith("?"):
                question_index = i
                break
        if question_index != -1:
            break

    # ✅ CASE 1: Passage-based question found
    if question_index != -1:
        # Take up to 12 lines BEFORE the question for context
        start = max(0, question_index - 12)
        passage = lines[start:question_index + 1]
        return "\n".join(passage)

    # ✅ CASE 2: MCQ or short theory — last meaningful chunk
    return "\n".join(lines[-6:])
