"""
make.fun contest entry: Wallet Horoscope.

This program writes a specific horoscope text to 'entry.txt' in the output directory.
The output directory is determined by the MAKEFUN_OUTPUT_DIR environment variable,
defaulting to '/output' if not set.

Validation criteria:
- UTF-8 encoded.
- Between 1 and 140 characters.
- Single line (no newlines).
- At most 20 words.
"""

import os

def validate_and_write():
    text = "Mercury retrograde: your wallet forgives the market this week, checks the chart at 3am anyway, calls red candles opportunities."
    text = text.strip()
    
    # Validation
    assert text, "Error: Text is empty."
    
    try:
        text.encode('utf-8')
    except UnicodeEncodeError:
        print("Error: Text is not valid UTF-8.")
        return

    char_count = len(text)
    word_count = len(text.split())
    
    assert 1 <= char_count <= 140, f"Error: Text length ({char_count}) must be between 1 and 140 characters."
    assert "\n" not in text and "\r" not in text, "Error: Text must be a single line."
    assert word_count <= 20, f"Error: Text has {word_count} words, but must have at most 20."

    # Output Directory
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    file_path = os.path.join(output_dir, "entry.txt")
    
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)
    
    print(f"Successfully wrote entry to {file_path}")

    # Read back and verify
    with open(file_path, "r", encoding="utf-8") as f:
        read_text = f.read()
    
    assert read_text == text, "Verification failed: File content does not match the intended text."
    print("Verification successful: File content matches the intended text exactly.")

    # Print counts
    print(f"Character count: {char_count}")
    print(f"Word count: {word_count}")

if __name__ == "__main__":
    validate_and_write()
