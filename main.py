import time

# 10-Question Test Set with Expected Answers
test_set = [
    ("What is the capital of Pakistan?", "Islamabad"),
    ("What is 5 + 7?", "12"),
    ("What is the capital of France?", "Paris"),
    ("What is 10 * 3?", "30"),
    ("Who is the founder of Pakistan?", "Quaid-e-Azam Muhammad Ali Jinnah"),
    ("What is the largest city of Pakistan?", "Karachi"),
    ("What is 100 - 25?", "75"),
    ("What is the national language of Pakistan?", "Urdu"),
    ("What is 2 + 2?", "4"),
    ("What is the currency of Pakistan?", "Rupee"),
]

# Agent ke jawab (simulated agent answers)
agent_answers = [
    "Islamabad", "12", "Paris", "30", "Quaid-e-Azam Muhammad Ali Jinnah",
    "Karachi", "75", "Urdu", "4", "Rupee"
]

correct = 0
total_cost = 0.0
total_time = 0.0
COST_PER_TASK = 0.01

print("Evaluating Agent on 10 Questions...\n")

for i, (question, expected) in enumerate(test_set):
    start = time.time()
    answer = agent_answers[i]
    # simulate agent thinking time
    time.sleep(0.2)
    end = time.time()

    time_taken = end - start
    total_time += time_taken
    total_cost += COST_PER_TASK

    is_correct = answer.lower() == expected.lower()
    if is_correct:
        correct += 1
        status = "CORRECT"
    else:
        status = " WRONG"

    print(f"Q{i+1}: {question}")
    print(f"Expected: {expected} | Agent: {answer} | {status} | Time: {time_taken:.2f}s | Cost: ${COST_PER_TASK:.2f}\n")

accuracy = (correct / 10) * 100
print("="*40)
print(f"FINAL RESULTS:")
print(f"Accuracy: {correct}/10 = {accuracy}%")
print(f"Total Cost: ${total_cost:.2f}")
print(f"Total Time: {total_time:.2f}s")
print(f"Avg Time per Task: {total_time/10:.2f}s")
print(f"Avg Cost per Task: ${total_cost/10:.2f}")
