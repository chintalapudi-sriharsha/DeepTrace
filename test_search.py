
from ddgs import DDGS

query = "deep learning models"

backends = ["auto", "bing", "brave", "duckduckgo"]

for backend in backends:
    print(f"\nTesting backend: {backend}")

    try:
        results = DDGS().text(
            query,
            max_results=5,
            backend=backend
        )

        results = list(results)

        print("SUCCESS")
        print("Results:", len(results))

        if results:
            print("First result:", results[0])

    except Exception as error:
        print("FAILED")
        print("Error type:", type(error).__name__)
        print("Error details:", str(error))
