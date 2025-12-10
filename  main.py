from orchestrator import run_pipeline

print("=== Local Investor Search Agent ===")

while True:
    q = input("\nEnter your query: ")

    if q.lower() in ("exit", "quit"):
        break

    result = run_pipeline(q)

    print("\n===== RESULT =====")
    print(result)
