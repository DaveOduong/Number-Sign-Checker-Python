# Number Sign Checker (Python)

A simple Python command-line program that determines whether a number is positive, negative, or zero.

## How It Works

1. Prompts the user to enter a number.
2. Removes leading and trailing whitespace using `strip()`.
3. Converts the input to a floating-point number using `float()`.
4. Uses conditional statements to classify the number:
   - **Positive:** Greater than zero.
   - **Negative:** Less than zero.
   - **Zero:** Equal to zero.
5. Handles invalid input using `try-except` and displays an error message.

## Usage

Run the script:

```bash
python sign_checker.py
```

## Example Outputs

```text
Enter a number: 15
Positive

Enter a number: -8
Negative

Enter a number: 0
Zero

Enter a number: 4.5
Positive

Enter a number: abc
Invalid number.
```

## Technical Details

- **Language:** Python 3
- **Function:** `classify_sign(n)`
- **Data type:** `float`
- **Decision making:** Uses `if`, `elif`, and `else`.
- **Input validation:** Uses `try-except` to handle invalid numeric input.
- **Return type:** String.
- **Time complexity:** O(1)
- **Space complexity:** O(1)
