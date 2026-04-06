# Hotel AI Agent (Prototype)

This project demonstrates a production-style AI assistant for hotel operations, designed to:

- automate guest interactions
- execute operational workflows (late checkout, stay extension)
- unlock revenue opportunities through contextual upsell

The system combines LLM-based intent understanding, tool orchestration, hybrid retrieval (keyword + semantic), and stateful conversation handling.

---

## Key Capabilities

- Natural language understanding (intent + slot extraction)
- Workflow orchestration (availability → pricing → confirmation)
- Hybrid retrieval (fast keyword + semantic fallback)
- Session memory (stateful interactions)
- Revenue-aware flows (breakfast add-on, room upgrades)

---

## Demo Flow

1. Guest asks:
   "Can I check out 2 hours late?"

2. System:
   - checks availability
   - calculates pricing
   - asks for confirmation

3. Guest confirms:
   "Yes please go ahead"

4. System:
   - confirms late checkout
   - suggests:
     - breakfast add-on
     - room upgrade options

5. Guest continues:
   "Add breakfast"
   → system provides pricing and proceeds

---

## Architecture

- `classifier.py` → intent parsing
- `orchestrator.py` → workflow engine
- `tools.py` → business logic (availability, pricing)
- `hybrid_retriever.py` → keyword + semantic retrieval
- `knowledge_base.py` → hotel policies
- `session_store.py` → conversation state

---

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# add your API keys
python main.py