# System Prompts and Zero-Shot Classification

## Project Overview

This project demonstrates how system prompts influence the performance of a Large Language Model (LLM) in a customer-support ticket classification task.

A customer-support classifier is developed using the Google Gemini API. It classifies customer tickets into predefined categories and assigns a priority level.

The experiment evaluates three versions of system prompts to understand how removing output-format instructions and constraints affects classification accuracy.

The same 10 customer-support tickets are evaluated using all three prompt versions.

## Objectives

- Understand system prompts and zero-shot prompting.
- Design a system prompt containing Role, Task, Tone, Constraints, and Output Format.
- Create 10 customer-support tickets with manually defined expected labels.
- Classify tickets without providing examples (zero-shot classification).
- Compare three system prompt versions.
- Calculate classification accuracy for each version.
- Store prompts in versioned files and maintain the project using Git and GitHub.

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
| Git and GitHub | Version control |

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
├── .gitignore
└── README.md
```

**Note:** The `.env` file contains the private Gemini API key and must not be uploaded to GitHub.

## Task 1: System Prompt Design

A system prompt defines the role, instructions, behavior, and expected response of an LLM.

### V1 – Full System Prompt

The first version contains all five required components:

1. **Role:** Defines the model as an experienced customer-support ticket classifier.
2. **Task:** Instructs the model to identify the best-fit category and priority.
3. **Tone:** Requires neutral, concise, and professional responses.
4. **Constraints:** Provides classification rules, allowed labels, and priority definitions.
5. **Output Format:** Requires the model to return a JSON response with exactly two keys: `category` and `priority`.

### V2 – Without Output Format

The second version removes only the Output Format section from V1.

The following sections remain unchanged:

- Role
- Task
- Tone
- Constraints

The model can now provide its classification without being restricted to the specified JSON output structure.

In this experiment, V1 returned JSON responses, while V2 returned plain-text responses such as "Category: Billing Priority: High". Although the response structure changed, both versions achieved the same classification accuracy of 80%.

### V3 – Without Constraints

The third version removes the Constraints section from V2.

It retains:

- Role
- Task
- Tone

This experiment evaluates how removing explicit classification rules and priority guidelines affects the model's predictions.

### Prompt Version Comparison

| Component | V1 | V2 | V3 |
|---|:---:|:---:|:---:|
| Role | Yes | Yes | Yes |
| Task | Yes | Yes | Yes |
| Tone | Yes | Yes | Yes |
| Constraints | Yes | Yes | No |
| Output Format | Yes | No | No |

Only one prompt component is removed at each stage to make the comparison controlled.

## Task 2: Zero-Shot Classification

Zero-shot prompting means asking an LLM to perform a task without providing worked examples in the prompt.

In this experiment, 10 customer-support tickets were created and stored in `tickets.json`.

Each ticket was classified using all three system prompt versions.

The model predicts two values:

- Customer-support category
- Ticket priority

### Classification Categories

- Billing
- Technical
- Account
- Shipping
- Refund
- Other

### Priority Levels

- Low
- Medium
- High
- Urgent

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

Total tickets: **10**

Total classification runs: **30** (10 tickets × 3 prompt versions).

## Task 3: Experimental Results

All three prompt versions were evaluated using:

- The same 10 customer-support tickets.
- The same manually defined expected labels.
- The same Gemini model: `gemini-3.5-flash-lite`.
- The same classification and accuracy calculation logic.

A prediction is considered correct only when both the predicted category and priority match the expected labels.

### Accuracy Comparison

| Prompt Version | Correct | Incorrect | Accuracy |
|---|---:|---:|---:|
| V1 – Full Prompt | 8 | 2 | 80% |
| V2 – Without Output Format | 8 | 2 | 80% |
| V3 – Without Constraints | 7 | 3 | 70% |

### Accuracy Visualization

```text
V1 | ████████░░ 80%
V2 | ████████░░ 80%
V3 | ███████░░░ 70%
```

### Accuracy Calculation

Formula:

**Accuracy = (Correct Predictions / Total Predictions) × 100**

**V1 – Full Prompt**

(8 / 10) × 100 = **80%**

**V2 – Without Output Format**

(8 / 10) × 100 = **80%**

**V3 – Without Constraints**

(7 / 10) × 100 = **70%**

## Task 4: Prediction Analysis

### V1 – Full Prompt

Correct predictions: 8 out of 10.

Incorrect predictions:

| Ticket | Predicted | Expected |
|---|---|---|
| T05 | Refund, High | Refund, Medium |
| T07 | Account, Low | Other, Low |

Accuracy: **80%**

### V2 – Without Output Format

Correct predictions: 8 out of 10.

Incorrect predictions:

| Ticket | Predicted | Expected |
|---|---|---|
| T05 | Refund, High | Refund, Medium |
| T07 | Account, Low | Other, Low |

Accuracy: **80%**

The evaluation code supports both JSON and plain-text responses. When JSON parsing is unsuccessful, the scorer uses regular expressions to extract the predicted category and priority from the plain-text response. This may explain why V2 maintained the same 80% accuracy as V1 despite removing the output-format requirement.

### V3 – Without Constraints

Correct predictions: 7 out of 10.

Incorrect predictions:

| Ticket | Predicted | Expected |
|---|---|---|
| T06 | Account, High | Account, Urgent |
| T07 | Account, Low | Other, Low |
| T08 | Technical, Urgent | Technical, High |

Accuracy: **70%**

## Task 5: Observations and Findings

1. V1 achieved 80% accuracy using the complete system prompt.
2. V2 also achieved 80% accuracy after removing the output-format instructions.
3. V3 achieved 70% accuracy after removing the constraints.
4. Removing the output format did not change the overall accuracy in this experiment.
5. Removing constraints reduced accuracy by 10 percentage points compared with V1 and V2.

### Key Observations

- V1 and V2 both achieved 80% accuracy, showing that removing the output-format requirement did not change classification correctness in this experiment.
- V1 returned structured JSON responses, whereas V2 returned plain-text classification responses.
- Removing the output format changed the response structure and parsing requirements, but did not improve or reduce the measured accuracy.
- V3 achieved 70% accuracy after removing the constraints, indicating that explicit classification and priority guidelines helped the model in this experiment.
- T05 and T07 were incorrectly classified in both V1 and V2.
- T07 was also incorrectly classified in V3.
- T06 and T08 received incorrect priority predictions in V3.

### Analysis of Repeated Errors

- **T05:** The model predicted High priority, while the expected priority was Medium. The ticket describes a delayed refund, which may lead to different interpretations of urgency.
- **T07:** The model classified a general plan enquiry as Account instead of Other. This highlights possible ambiguity in category selection.
- **T06:** Without constraints in V3, the model assigned High instead of Urgent to a suspected account compromise.
- **T08:** Without constraints in V3, the model assigned Urgent instead of High to a checkout problem.

These observations are specific to this 10-ticket dataset and should not be treated as general conclusions about all language models.

### Main Finding

The experiment suggests that explicit constraints can help guide a language model when classifying customer-support tickets, particularly when deciding priority levels.

However, these findings are limited to the selected Gemini model and the 10-ticket dataset. A larger dataset and repeated experiments would be necessary to draw broader conclusions.

## Task 6: Implementation Details

The project uses Python and the Google Gemini API to perform classification.

The `main.py` program follows these steps:

1. Loads API credentials from the `.env` file.
2. Reads 10 customer-support tickets from `tickets.json`.
3. Loads the system prompts from the `prompts/` directory.
4. Sends each ticket to Gemini using the selected system prompt.
5. Extracts the predicted category and priority from the response.
6. Compares the predictions with the manually defined expected labels.
7. Calculates accuracy for each prompt version.
8. Saves all predictions and accuracy summaries.

The model is configured with `temperature=0` to reduce randomness.

A 5-second delay is included between API requests to help manage the Gemini API request rate.

## Task 7: Generated Results

After successfully executing `main.py`, the program generates two result files.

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
========================================

V1: 8/10 (80.00%)
V2: 8/10 (80.00%)
V3: 7/10 (70.00%)
```

## Installation and Execution

### Prerequisites

- Python 3.10 or above
- Visual Studio Code
- Google account
- Gemini API key

### Step 1: Clone the Repository

```bash
git clone https://github.com/kalyanasundar66/Week4-Day3-FirstHalf-Task1-System-Prompts-and-Zero-Shot.git
```

Navigate into the cloned project:

```bash
cd Week4-Day3-FirstHalf-Task1-System-Prompts-and-Zero-Shot
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Gemini API

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Get an API key from:

https://aistudio.google.com/apikey

**Important:** Never upload your `.env` file or expose your API key in GitHub.

### Step 5: Run the Project

```bash
python main.py
```

### Step 6: View the Results

After execution, open:

```text
results/predictions.csv
results/accuracy_summary.txt
```

## Final Conclusion

This project demonstrates how system prompts influence zero-shot classification performance in a Large Language Model.

Three prompt versions were evaluated using 10 customer-support tickets and the Google Gemini API.

The full system prompt (V1) achieved 80% accuracy. Removing the output-format instructions (V2) maintained the same 80% accuracy. Removing constraints (V3) reduced accuracy to 70%.

The results demonstrate that output formatting primarily influenced the response structure in this experiment, while explicit constraints helped guide classification decisions.

Overall, this project provided practical experience in:

- System prompt design
- Zero-shot classification
- Prompt versioning
- LLM API integration
- Prediction evaluation
- Accuracy calculation
- Python programming
- Git and GitHub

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

**Project Status:** Experiment completed successfully

**Final Recorded Results:** V1 – 80% | V2 – 80% | V3 – 70%