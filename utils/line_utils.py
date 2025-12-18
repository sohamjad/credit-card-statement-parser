import re

def find_value_after_label(lines, label_keywords, value_pattern, window=4):
    """
    lines: list of text lines
    label_keywords: list of words that identify the label
    value_pattern: regex for the value
    window: how many lines after label to search
    """
    for i, line in enumerate(lines):
        if all(word.lower() in line.lower() for word in label_keywords):
            for j in range(1, window + 1):
                if i + j < len(lines):
                    match = re.search(value_pattern, lines[i + j])
                    if match:
                        return match.group(1)
    return None
