# Risk checklist — Support Agent v1.0

Date: 2026-08-27

1. **Hallucination:** The agent answers only documented policy topics. Out-of-scope or high-risk topics are routed to a human; it must not invent refund, delivery, or payment outcomes.
2. **Model training and privacy:** Customer data is not used to train a model without explicit consent. The internal synthetic eval contains no customer data.
3. **Service shutdown:** On termination, the customer can export knowledge-base content and ticket logs as CSV/JSON within 30 days; data is then deleted according to the retention policy.
