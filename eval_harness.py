import requests
import time

BASE_URL = "http://localhost:8000"

GOLDEN_QUERIES = [
    "What is the main purpose of the StackMap project?",
    "Which technologies are used in the frontend?",
    "How does the ingestion pipeline work?",
    "What database is used for the graph visualization?",
    "How do I setup the backend environment?"
]

def run_eval():
    print("🚀 Starting Reliability Evaluation...")
    results = []
    
    for query in GOLDEN_QUERIES:
        print(f"Testing: '{query}'...")
        try:
            start_time = time.time()
            response = requests.post(f"{BASE_URL}/query", json={"question": query})
            end_time = time.time()
            
            if response.status_code == 200:
                data = response.json()
                results.append({
                    "query": query,
                    "confidence": data.get("confidence", 0),
                    "latency": end_time - start_time,
                    "status": "PASS" if data.get("confidence", 0) > 0.7 else "LOW_CONFIDENCE"
                })
            else:
                results.append({"query": query, "status": "FAIL", "error": response.text})
        except Exception as e:
            results.append({"query": query, "status": "ERROR", "error": str(e)})

    print("\n--- Evaluation Summary ---")
    passed = len([r for r in results if r["status"] == "PASS"])
    low_conf = len([r for r in results if r["status"] == "LOW_CONFIDENCE"])
    avg_conf = sum([r.get("confidence", 0) for r in results]) / len(results) if results else 0
    
    print(f"✅ Passed: {passed}/{len(GOLDEN_QUERIES)}")
    print(f"⚠️ Low Confidence: {low_conf}/{len(GOLDEN_QUERIES)}")
    print(f"📊 Average Confidence: {avg_conf:.2f}")
    
    for r in results:
        print(f"[{r['status']}] {r['query']} (Conf: {r.get('confidence', 'N/A')}, Time: {r.get('latency', 0):.2f}s)")

if __name__ == "__main__":
    run_eval()
