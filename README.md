# Loop Problem Generator 

A lightweight Flask application designed to help users practice Python loop problems with bilingual support (English & Kannada). It includes dynamic test case execution, hints, and reference solutions without relying on external network calls or AI services.

---

## Features

- **Hardcoded Problem Bank:** Includes problems categorized across Easy, Medium, and Hard difficulty levels.
- **Bilingual Interface:** Supports both English and Kannada descriptions, examples, and hints.
- **Code Execution & Testing:** Dynamically executes user-submitted code in an isolated environment against multiple predefined test cases.
- **Progressive Hints:** Reveal hints step-by-step.
- **Solution Reveal:** View optimized reference solutions along with detailed explanations.

---

## File Structure

Ensure your project files are organized as follows:

```text
.
├── app.py                # Main Flask application entry point
├── requirements.txt      # Python dependencies
├── README.md             # Project documentation
└── templates/
    └── index1.html       # Main HTML template file
