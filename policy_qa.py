# Internal Policy Q&A Assistant

POLICIES = {
    "P01": "A coordinator must approve a roster change before it takes effect.",
    "P02": "Staff must record an incident in the incident register before the end of the shift."
}

FALLBACK = "Sorry, I couldn't find an answer in the available policies."


def answer_policy_question(question):

    # Convert question into lowercase words
    question = question.lower()
    words = set(question.split())

    # Check for relevant P01 keywords
    p01_match = (
        ("roster" in words and "change" in words)
        or ("roster" in words and "approve" in words)
        or ("coordinator" in words and "roster" in words)
    )

    # Check for relevant P02 keywords
    p02_match = (
        ("incident" in words and "record" in words)
        or ("incident" in words and "register" in words)
        or ("incident" in words and "shift" in words)
    )

    # Identify matching policies
    matching_policies = []

    if p01_match:
        matching_policies.append("P01")

    if p02_match:
        matching_policies.append("P02")

    # Return fallback if no policy or multiple policies match
    if len(matching_policies) != 1:
        return {
            "answer": FALLBACK,
            "source_ids": []
        }

    # Retrieve the relevant policy
    policy_id = matching_policies[0]
    policy_text = POLICIES[policy_id]

    return {
        "answer": policy_text,
        "source_ids": [policy_id]
    }


# Test the questions
if __name__ == "__main__":

    questions = [
        "Who approves a roster change?",
        "When should I record an incident?",
        "How much can staff claim for travel?",
        "Is the coordinator involved in an incident?",
        "Tell me about the roster"
    ]

    for question in questions:

        result = answer_policy_question(question)

        print("\nQuestion:", question)
        print("Answer:", result["answer"])
        print("Source IDs:", result["source_ids"])
