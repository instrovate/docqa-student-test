import os, time, requests
def chat(messages, temperature=0):
    """Calls any OpenAI-compatible chat endpoint using YOUR free key.
    Free keys have per-minute limits, so a 429 waits and tries again."""
    for attempt in range(6):
        r = requests.post(os.environ["LLM_BASE_URL"].rstrip("/") + "/chat/completions",
            headers={"Authorization": "Bearer " + os.environ["LLM_API_KEY"]},
            json={"model": os.environ["LLM_MODEL"], "messages": messages, "temperature": temperature}, timeout=60)
        if r.status_code == 429 and attempt < 5:
            time.sleep(min(float(r.headers.get("retry-after", 0) or 0) or 4 * (attempt + 1), 30))
            continue
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]
