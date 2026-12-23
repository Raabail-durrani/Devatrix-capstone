# Scope — Customer Support & Operations Assistant (Part 1)

## Goal
Help support staff answer customer questions faster and consistently,
using only approved policy documents and read-only order data.

## In scope (three features)
1. Policy answers with citations — answers come only from the four policy
   documents, with the source document named in every answer. If the
   answer is not in the policies, the assistant refuses clearly.
2. Read-only order lookup — staff can check an order's status by order ID.
   The assistant cannot create, change, or cancel orders.
3. Ticket drafting with explicit approval — the assistant drafts a support
   ticket, but it is saved only after a human explicitly confirms.

## Non-goals
- No refunds or payments.
- No order creation, cancellation, or editing.
- No direct messaging to customers without staff review.
- No use of real customer data.

## Success measures
- Grounded answers: every policy answer cites its source document.
- Correct lookups: order status matches the stored record.
- Approval compliance: no ticket is saved without human confirmation.
- Response time: an answer in seconds instead of manual searching.

## Part 1 deliverable
Discovery notes, this scope, workflow and architecture documents,
synthetic data, acceptance criteria, and a working prototype of the
policy Q&A feature.