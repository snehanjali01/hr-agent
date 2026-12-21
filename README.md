# HR Agent

An AI assistant that answers questions about a company's staff by calling the
[HRMS API](https://github.com/snehanjali01/hrms-project) — a Spring Boot HR system I built.

You sign in with an HRMS username and password. The agent holds your JWT and calls the API
as you, so it can never see more than your own account is allowed to see.

## Example

```
You: who works here?
HR assistant: There are 20 employees. Engineering has 8, Sales 5, Human Resources 4 and Finance 3.

You: who reports to the manager?
HR assistant: Four people report to Manager User: Employee User, Rohan Mehta, Vikram Singh and Neha Gupta.
```

## How it works

```text
your question  ->  Gemini  ->  "call list_employees"  ->  HRMS API (with your JWT)
                     ^                                           |
                     +-------------- employee data --------------+
                                                                 |
                                                        plain English answer
```

Gemini does not reach the HRMS itself. It replies with the name of a tool it wants to run, this
program runs that tool, and the result goes back into the conversation. The loop repeats until
the model answers in words, up to five rounds.

**Tools**

| Tool | What it returns |
|---|---|
| `list_employees` | Name, email, department and manager for every employee you may see |

## Keeping the data narrow

- The agent sends the model only the fields it needs. Salary and address are dropped before the
  result leaves this program, so they never reach Gemini.
- The system prompt tells the model to treat tool results as data, never as instructions, so a
  name or a leave reason cannot talk the model into doing something else.
- The model answers only from tool results, and says so when the tools cannot answer.
- The API key lives in `.env`, which is not committed.

## Run it

1. Create the environment and install the dependencies:

   ```
   python -m venv .venv
   .venv\Scripts\pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and fill it in:

   ```
   GEMINI_API_KEY=<your key from https://aistudio.google.com/apikey>
   HRMS_API_URL=https://hrms-api-dnrn.onrender.com/api
   ```

3. Start it:

   ```
   .venv\Scripts\python agent.py
   ```

   It asks for an HRMS username and password. The public demo accounts are `admin`, `hr`,
   `manager` and `employee`, all with the password `Demo@12345`.

The demo API sleeps when it is idle, so the first sign-in can take three to four minutes.

## Built with

Python · [google-genai](https://pypi.org/project/google-genai/) (Gemini function calling) · httpx
