# Data Dictionary

## policies/ (Markdown files)
Four approved policy documents: delivery, returns, warranty, and support.
These are the only sources the assistant may answer policy questions from.

## orders.json
- order_id: fictional unique ID, format ORD-XXXX
- status: pending, processing, shipped, delivered, cancelled, or returned
- product: fictional product name
- quantity: number of items in the order
- order_date: date the order was placed (YYYY-MM-DD)

## ticket_format.json
Sample structure of a support ticket draft.
- ticket_id: fictional ticket ID, format TKT-XXX
- order_id: the order the issue is about
- issue: description of the customer's problem
- priority: low, medium, or high
- status: draft_not_saved until a human approves saving
- created_by: who drafted the ticket
- approved_by_human: must become true through a human action in Python,
  never by the model alone

All data in this project is synthetic. No real customer names, addresses,
phone numbers, or payment details are used anywhere.