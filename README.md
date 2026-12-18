# System Prompts and Zero-Shot Classification

## Project Overview

This project demonstrates how system prompts influence the performance of a Large Language Model (LLM) in a customer-support ticket classification task.

A customer-support classifier is built using the Google Gemini API. It classifies customer tickets into predefined categories and assigns a priority level.

The experiment uses three versions of system prompts to understand how removing output-format instructions and constraints affects classification accuracy.

The same 10 customer-support tickets are evaluated against all three prompt versions.

## Objectives

- Understand system prompts and zero-shot prompting.
- Create a structured system prompt with Role, Task, Tone, Constraints and Output Format.
- Classify 10 customer-support tickets without providing examples.
- Experiment with different system prompt versions.
- Compare predicted categories and priorities against expected labels.
- Calculate classification accuracy for each prompt version.
- Maintain prompt versions using separate text files.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Gemini API | LLM-based classification |
| Gemini 3.5 Flash Lite | Language model |
| Google GenAI SDK | API integration |
| JSON | Customer ticket storage |
| CSV | Prediction results |
| python-dotenv | API key management |
| Git & GitHub | Version control |

## Project Structure

```text
System Prompts and Zero-Shot/
│
├── prompts/
│   ├── v1.txt
│   ├── v2.txt
│   └── v3.txt
│
├── results/
│   ├── predictions.csv
│   └── accuracy_summary.txt
│
├── main.py
├── tickets.json
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

## Task 1: System Prompt Design

A system prompt defines the role, instructions and expected behavior of an LLM.

### V1 – Full System Prompt

The first version includes all five required components:

1. **Role:** Defines the model as an experienced customer-support ticket classifier.
2. **Task:** Classifies customer tickets into a category and priority.
3. **Tone:** Maintains a neutral, concise and professional response.
4. **Constraints:** Defines classification rules and priority guidelines.
5. **Output Format:** Requires the model to return a structured JSON response.

The model uses the following categories:

- Billing
- Technical
- Account
- Shipping
- Refund
- Other

Priority levels:

- Low
- Medium
- High
- Urgent

### V2 – Without Output Format

The second version removes only the Output Format section from V1.

The Role, Task, Tone and Constraints remain unchanged.

The model is allowed to respond without a prescribed JSON structure.

### V3 – Without Constraints

The third version removes the Constraints section from V2.

It retains:

- Role
- Task
- Tone

This version evaluates classification behavior with fewer explicit instructions.

## Task 2: Zero-Shot Classification

Zero-shot prompting means asking an LLM to perform a task without providing worked examples in the prompt.

In this experiment, 10 customer-support tickets were created.

Each ticket was classified using all three system prompt versions.

The model predicted:

- Customer-support category
- Ticket priority

The predictions were compared against manually defined expected labels.

A prediction was considered correct only when both the category and priority matched.

### Customer-Support Ticket Dataset

| Ticket ID | Expected Category | Expected Priority |
|---|---|---|
| T01 | Billing | High |
| T02 | Technical | High |
| T03 | Account | Medium |
| T04 | Shipping | High |
| T05 | Refund | Medium |
| T06 | Account | Urgent |
| T07 | Other | Low |
| T08 | Technical | High |
| T09 | Shipping | Low |
| T10 | Technical | Urgent |

Total tickets: 10.

## Task 3: Experimental Results

All three prompt versions were executed using the same Gemini model and the same 10 customer-support tickets.

### Accuracy Comparison

| Prompt Version | Correct | Incorrect | Accuracy |
|---|---:|---:|---:|
| V1 – Full Prompt | 8 | 2 | 80% |
| V2 – Without Output Format | 9 | 1 | 90% |
| V3 – Without Constraints | 9 | 1 | 90% |

### Accuracy Visualization

```text
V1 | ████████░░ 80%
V2 | █████████░ 90%
V3 | █████████░ 90%
```

### Accuracy Calculation

Accuracy is calculated using:

Accuracy = (Correct Predictions / Total Predictions) × 100

**V1:**

(8 / 10) × 100 = 80%

**V2:**

(9 / 10) × 100 = 90%

**V3:**

(9 / 10) × 100 = 90%

## Task 4: Prediction Analysis

### V1 – Full Prompt

Correct predictions: 8 out of 10.

Incorrect predictions:

| Ticket | Predicted | Expected |
|---|---|---|
| T05 | Refund, High | Refund, Medium |
| T07 | Account, Low | Other, Low |

Accuracy: 80%.

### V2 – Without Output Format

Correct predictions: 9 out of 10.

Incorrect prediction:

| Ticket | Predicted | Expected |
|---|---|---|
| T05 | Refund, High | Refund, Medium |

Accuracy: 90%.

### V3 – Without Constraints

Correct predictions: 9 out of 10.

Incorrect prediction:

| Ticket | Predicted | Expected |
|---|---|---|
| T07 | Account, Low | Other, Low |

Accuracy: 90%.

## Task 5: Observations and Findings

1. V1 achieved 80% accuracy with the complete system prompt.
2. V2 achieved 90% accuracy after removing the output-format instructions.
3. V3 also achieved 90% accuracy after removing constraints.
4. V2 and V3 performed better than V1 on this particular dataset.

### Key Observations

- Removing the output-format instructions improved the measured accuracy in this experiment.
- Removing constraints did not provide any additional accuracy improvement.
- T05 was consistently misclassified in V1 and V2.
- T07 was misclassified in V1 and V3.
- Prompt instructions influenced the model's classification behavior.

These results are specific to the selected model and 10-ticket dataset. A larger dataset and repeated experiments would be needed to establish more general conclusions.

## Task 6: Implementation Details

The project uses Python to connect to the Gemini API.

The main program performs the following steps:

1. Loads API credentials from the `.env` file.
2. Reads 10 customer-support tickets from `tickets.json`.
3. Loads each system prompt from the `prompts/` directory.
4. Sends tickets to the Gemini model for classification.
5. Extracts the predicted category and priority.
6. Compares predictions against expected labels.
7. Calculates accuracy for each prompt version.
8. Saves predictions and accuracy summaries.

A 5-second delay is included between API requests to help manage the Gemini free-tier request rate.

## Task 7: Generated Results

After successful execution, the program generates two result files.

### predictions.csv

Contains:

- Prompt version
- Ticket ID
- Predicted category
- Predicted priority
- Expected category
- Expected priority
- Correctness status
- Raw model response

### accuracy_summary.txt

Contains the final accuracy comparison:

```text
System Prompts and Zero-Shot Results

V1: 8/10 (80.00%)
V2: 9/10 (90.00%)
V3: 9/10 (90.00%)
```

## Installation and Execution

### Prerequisites

- Python 3.10 or above
- VS Code
- Google account
- Gemini API key

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project folder:

```bash
cd System-Prompts-and-Zero-Shot
```

### Step 2: Create Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Gemini API

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Get an API key from:

https://aistudio.google.com/apikey

Keep your API key private. Never upload `.env` to GitHub.

### Step 5: Run the Project

```bash
python main.py
```

### Step 6: View Results

After successful execution, check:

```text
results/predictions.csv
results/accuracy_summary.txt
```

## Final Conclusion

This project demonstrates the importance of system prompts in zero-shot classification.

Three system prompt versions were evaluated using 10 customer-support tickets and the Google Gemini API.

The full prompt (V1) achieved 80% accuracy, while V2 and V3 both achieved 90%.

The experiment shows that changing prompt instructions can influence the classification results of an LLM. However, the results also demonstrate that removing instructions does not always lead to better performance.

Overall, this experiment provided practical experience with system prompt design, zero-shot classification, prompt versioning, API integration and accuracy evaluation.

## Skills Demonstrated

- Prompt Engineering
- System Prompt Design
- Zero-Shot Learning
- Large Language Models (LLMs)
- Google Gemini API Integration
- Python Programming
- JSON Data Handling
- Classification and Evaluation
- Accuracy Calculation
- Prompt Versioning
- Git and GitHub

---

**Project Status:** Completed Successfully

**Experiment Results:** V1 – 80% | V2 – 90% | V3 – 90%