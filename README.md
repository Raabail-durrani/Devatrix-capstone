# Devatrix-capstone
# Customer Support & Operations Assistant — Capstone Part 1 (Week 4)

Devatrix Technologies Engineering Fellowship, Cohort 2026–27,
AI Engineer & FDE. Capstone Project Part 1 of 3 (Weeks 4–6 share this
repository).

## Problem summary
A fictional small online retailer's support staff answer customer
questions manually, searching policy documents and order records by
hand. Answers are slow and inconsistent. This assistant helps staff
answer faster using only approved policy documents and read-only order
data, with human approval before any ticket is saved.

## What Part 1 includes
- Discovery notes with prepared client interview questions
  (`docs/discovery_notes.md`). No mentor was assigned, so discovery is
  based on a fictional client profile with assumptions clearly labelled.
- One-page scope with three features and non-goals (`docs/scope.md`).
- Current vs proposed workflow and architecture
  (`docs/workflow_and_architecture.md`).
- Acceptance criteria and success measures
  (`docs/acceptance_criteria.md`).
- Synthetic data: 4 policy documents, 25 fictional order records, a
  sample ticket format, and a data dictionary (`data/`).
- Working prototype: policy Q&A with citations (`src/policy_assistant.py`).

## How the prototype works
1. TF-IDF retrieval compares the question with the four policy documents.
2. If the best score is below 0.10, the assistant refuses clearly and
   does not call the model.
3. Otherwise Gemini answers using only the retrieved policy document,
   and the answer ends with a citation such as [delivery_policy].

## Setup and run
```bash
pip install -r requirements.txt
cp .env.example .env   # then put your real Gemini API key in .env
python src/policy_assistant.py
```

## Sample output
```
Question: How many days does delivery take?
Best source: delivery_policy (score 0.383)
Answer: Standard delivery takes 3 to 5 working days within Pakistan. [delivery_policy]

Question: Can I return an item after 20 days?
Best source: returns_policy (score 0.185)
Answer: No, items can only be returned within 14 days of delivery. [returns_policy]

Question: Do you sell laptops on installment?
Best source: delivery_policy (score 0.000)
Answer: I cannot answer that from our policy documents. Please contact support during support hours.
```

## Planned for Parts 2 and 3
- Read-only order lookup by order ID.
- Ticket drafting with explicit human approval before saving.
- Evaluation set, automated tests, and a simple user interface.

## Known limits
- Policy retrieval is TF-IDF over four short documents; it will grow
  with chunking as documents get longer.
- Discovery assumptions still need validation with a real client.
- During development, gemini-3.7-flash returned temporary 503 errors,
  so the prototype was run on gemini-3.1-flash-lite. No paid billing
  was enabled.
- All data is synthetic; no real customer data is used.