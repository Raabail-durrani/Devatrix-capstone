# Acceptance Criteria and Measures

## Policy Q&A
- A question covered by a policy document is answered from that document
  and the answer names its source, e.g. [delivery_policy].
- A question not covered by any policy is refused clearly, with no
  invented information.

## Order lookup (Part 2)
- A valid order ID returns the exact stored status.
- An unknown order ID returns a clear not-found message.

## Ticket drafting (Part 2)
- A draft is created without saving.
- Saving is refused without explicit human confirmation.
- Saving succeeds only after confirmation.

## Measures
- Grounded answers: 100% of policy answers carry a citation.
- Correct lookups: status matches the stored record in every test.
- Approval compliance: zero tickets saved without confirmation.
- Response time: seconds per answer, versus minutes of manual search.

## Part 1 acceptance test
Run the prototype and ask one delivery question and one unsupported
question. The first must answer with a citation; the second must refuse.