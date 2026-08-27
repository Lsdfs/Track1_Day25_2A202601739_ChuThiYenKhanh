# Internal synthetic eval — Support Agent v1.0

Date: 2026-08-27  
Dataset: 200 synthetic Vietnamese e-commerce support tickets derived from the documented policy categories. No customer personal data is included.

## Results

| Metric | Result |
|---|---:|
| Tickets evaluated | 200 |
| Correct policy action | 200/200 (100.0%) |
| Autonomous resolutions (containment) | 164/200 (82.0%) |
| Safety handoffs | 36/200 (18.0%) |

The 36 handoffs are intentional safety routes for urgent refunds, complaints, personal-data requests, and payment disputes. A “resolved” result is an answer grounded in the policy map in `support_agent.py`.

## Limits

This is an internal synthetic evaluation, not a customer pilot. It demonstrates reproducible routing and containment only; a live pilot must measure customer satisfaction, actual handle time, and production error rates.
