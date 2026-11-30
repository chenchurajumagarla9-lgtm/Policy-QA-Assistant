# Policy Q&A Assistant

A Python script that answers staff questions from two fictional internal policies and returns the supporting policy IDs.

## How it works

1. Converts the question to lowercase.
2. Selects a policy using keyword matching:
   - P01: the question contains "roster" and "approv"
   - P02: the question contains "incident" and "record"
3. Returns the selected policy text as the answer (a deterministic mock, no live model).
4. If neither rule matches, returns a fallback message and an empty list of source IDs.

## Policies

| ID | Policy |
|----|--------|
| P01 | A coordinator must approve a roster change before it takes effect. |
| P02 | Staff must record an incident in the incident register before the end of the shift. |

## How to run

Requires Python 3. No extra packages or API keys.

```bash
python policy_qa.py
```

## Output

```
Question: Who approves a roster change?
Answer: A coordinator must approve a roster change before it takes effect.
Source IDs: ['P01']

Question: When should I record an incident?
Answer: Staff must record an incident in the incident register before the end of the shift.
Source IDs: ['P02']

Question: How much can staff claim for travel?
Answer: Sorry, I couldn't find an answer in the available policies.
Source IDs: []
```

## Improvement before client rollout

I would replace simple keyword matching with tested retrieval over approved, versioned policies, with a relevance threshold and more test questions, because the current rules can miss differently worded questions or match questions that a policy does not fully answer.
