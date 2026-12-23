# Workflow and Architecture

## Current workflow (manual)
1. Customer sends a question on chat or email.
2. Support staff searches policy documents or old chats.
3. Staff checks the order spreadsheet manually for order questions.
4. Staff types a reply from scratch.
5. For complaints, staff writes a ticket manually in a separate sheet.

Problems: slow, inconsistent answers, risk of wrong policy information.

## Proposed workflow (with assistant)
1. Customer question is entered into the assistant by support staff.
2. For policy questions, the assistant searches only the four approved
   policy documents and drafts an answer with a citation.
3. For order questions, the assistant looks up the order ID (read-only)
   and shows the stored status.
4. For complaints, the assistant drafts a ticket. Nothing is saved until
   a staff member explicitly confirms.
5. Staff reviews every draft before sending anything to the customer.

## Architecture

    Support staff
         |
         v
    Assistant (Python)
      |          |             |
      v          v             v
    Policy     Order        Ticket
    Q&A        lookup       drafting
    (TF-IDF    (read-only   (draft only,
    retrieval  JSON data)   human approval
    + Gemini)               before saving)
      |
      v
    4 policy documents (Markdown)

## Design decisions
- Retrieval first: the model only sees retrieved policy text, so answers
  stay grounded and citable (same approach as Week 2).
- Read-only tools: order lookup cannot modify records (same control as
  Week 3).
- Human approval gate: ticket saving requires explicit confirmation in
  Python, never by the model alone.
- Synthetic data only: no real customer information anywhere.