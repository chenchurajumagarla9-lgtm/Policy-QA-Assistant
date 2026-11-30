
# Internal Policy Q&A Assistant

POLICIES = {
    "P01": "A coordinator must approve a roster change before it takes effect.",
    "P02": "Staff must record an incident in the incident register before the end of the shift."
}

FALLBACK = "Sorry, I couldn't find an answer in the available policies."


def answer_policy_question(question):
    question = question.lower()

    # Select the relevant policy
    if any(word in question for word in [
        "roster", "roster change", "coordinator"
    ]):
        policy_id = "P01"

    elif any(word in question for word in [
        "incident", "incident register", "record an incident"
    ]):
        policy_id = "P02"

    else:
        return {
            "answer": FALLBACK,
            "source_ids": []
        }

    # Generate a deterministic answer from selected policy text
    policy_text = POLICIES[policy_id]

    return {
        "answer": policy_text,
        "source_ids": [policy_id]
    }


# Test the three required questions
if __name__ == "__main__":

    questions = [
        "Who approves a roster change?",
        "When should I record an incident?",
        "How much can staff claim for travel?"
    ]

    for question in questions:
        result = answer_policy_question(question)

        print("\nQuestion:", question)
        print("Answer:", result["answer"])
        print("Source IDs:", result["source_ids"])
