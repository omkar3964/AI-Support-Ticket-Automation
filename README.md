# AI Support Ticket Automation

A beginner-friendly LangChain project that processes customer support tickets through a clear multi-stage workflow.

This is an **educational** application for learning LangChain fundamentals — not a production support system.

---

## 1. Project Overview

The app reads support tickets from a JSON file and runs each ticket through:

1. **Triage** — Classify category, priority, and language.
2. **Routing** — Send the ticket to a specialized analysis chain.
3. **Case Analysis** — Extract category-specific details.
4. **Resolution** — Decide what should happen next.
5. **Response** — Write a customer-facing reply.
6. **Final Output** — Save a structured JSON result.

---

## 2. Workflow

```text
Support Ticket
      |
      v
1. Ticket Triage
      |
      v
2. Routing (RunnableBranch)
      |
      +---- Billing Chain
      |
      +---- Technical Chain
      |
      +---- Account Chain
      |
      +---- Cancellation/Refund Chain
      |
      +---- Order/Delivery Chain
      |
      +---- General Chain
      |
      v
3. Case Analysis
      |
      v
4. Resolution Decision
      |
      v
5. Response Generation
      |
      v
6. Final Structured Output
```

Each stage has one responsibility. For example, the response generator does **not** invent a new business decision — it follows the resolution from Stage 4.

---

## 3. LangChain Concepts Demonstrated

| Concept | Where Used |
|---|---|
| LLM | All LLM chains via `ChatGoogleGenerativeAI` |
| Prompt Templates | Prompt files loaded into `ChatPromptTemplate` |
| Structured Output | Triage, case analysis, and resolution schemas |
| Routing | Category-based selection with `RunnableBranch` |
| Chains | Individual processing stages (`prompt \| llm`) |
| Runnables | Workflow composition and routing |
| Pydantic | Structured schemas in `src/schemas.py` |

---

## 4. Project Structure

```text
support-ticket-automation/
├── .env.example          # Example environment variables
├── .gitignore
├── README.md
├── requirements.txt
├── app.py                # Main entry point
├── data/
│   ├── support_tickets.json
│   └── output/           # Generated results go here
├── prompts/
│   ├── classification_prompt.txt
│   ├── case_analysis_prompt.txt
│   ├── resolution_prompt.txt
│   └── response_prompt.txt
└── src/
    ├── llm.py            # Create the GeminiAI chat model
    ├── schemas.py        # Pydantic models
    ├── chains.py         # Triage, routing, analysis, resolution, response
    └── workflow.py       # Connects the stages together
```

---

## 5. Setup

### Clone the Repository

```bash
git clone <your-repo-url>
cd AI-Support-Ticket-Automation
```

### Create a Virtual Environment

```bash
python -m venv venv
```

### Activate the Virtual Environment

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```


### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

1. Copy `.env.example` to `.env`.
2. Add your Gemini API key and model name.

```ini
GEMINI_API_KEY=your_real_api_key_here
GEMINI_MODEL=gpt-4o-mini
```

---

## 6. Run the Application

Run the following command from the project root:

```bash
python app.py
```

The application will:

- Load tickets from `data/support_tickets.json`.
- Process each ticket through the multi-stage workflow.
- Print processing progress in the terminal.
- Save results to `data/output/support_ticket_results.json`.

---

## 7. Example Output

### Terminal Output

```text
========================================
AI SUPPORT TICKET AUTOMATION
========================================

Processing ticket: TKT-1001
Category: billing
Priority: high
Routing to: Billing Chain
Resolution: escalate
Human Required: Yes

Processing ticket: TKT-1002
Category: technical
Priority: medium
Routing to: Technical Chain
Resolution: self_service
Human Required: No

========================================
Processing complete!
Results saved to:
data/output/support_ticket_results.json
========================================
```

### Example JSON Result

```json
{
  "ticket_id": "TKT-1001",
  "customer_name": "Neha Sharma",
  "category": "billing",
  "priority": "high",
  "language": "English",
  "resolution_type": "escalate",
  "recommended_action": "Send the case to billing for duplicate-charge verification.",
  "requires_human": true,
  "response": "Hi Neha, thanks for reaching out..."
}
```

---

## 8. How to Explore the Code

A suggested learning path for students:

1. Read `data/support_tickets.json` — Understand the input.
2. Read `src/schemas.py` — Understand structured data.
3. Read the prompt files in `prompts/` — Understand what we ask the LLM.
4. Read `src/chains.py` — Understand how prompts and LLMs become chains.
5. Read `src/workflow.py` — Understand how the stages connect.
6. Run `app.py` and inspect `data/output/support_ticket_results.json`.

### Suggested Experiments

- Change a prompt and re-run the application.
- Add a new sample support ticket.
- Adjust allowed priorities or resolution types in `schemas.py`.

---

## 9. Future Improvements

Ideas for future versions :

- RAG over a help-center knowledge base.
- Tool calling for order lookup or refund status.
- Database storage for tickets and results.
- Streamlit UI for demonstrations.
- Human-in-the-loop review before sending replies.
- Ticket history and conversation context.
- Evaluation and quality scoring.
- Monitoring and logging dashboards.

