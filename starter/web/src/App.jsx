import { useState } from "react";
const EXAMPLES = ["How many days do customers have to return an item?", "What is the minimum order quantity for Rosewood?", "Can I take leave on 20 October?"];

export default function App() {
  const [q, setQ] = useState(""); const [res, setRes] = useState(null); const [busy, setBusy] = useState(false);
  async function ask(text) {
    setBusy(true); setQ(text);
    try {
      const r = await fetch("/ask", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ question: text }) });
      setRes(await r.json());
    } catch { setRes({ error: "Could not reach the API. Is it still running on port 8000?" }); }
    setBusy(false);
  }
  return (
    <div style={{ maxWidth: 820, margin: "2rem auto", fontFamily: "system-ui" }}>
      <h1>Ask the Gift and Bliss documents</h1>
      <input value={q} onChange={(e) => setQ(e.target.value)} onKeyDown={(e) => e.key === "Enter" && ask(q)} placeholder="Ask a question about the documents..." style={{ width: "100%", padding: 10 }} />
      <p>{EXAMPLES.map((x) => <button key={x} onClick={() => ask(x)} style={{ marginRight: 8 }}>{x}</button>)}</p>
      {busy && <p>Thinking...</p>}
      {res?.error && <p style={{ color: "crimson" }}>{res.error}</p>}
      {res && !res.error && <p>{res.answer}</p>}
      {/* TODO (M7): show the sources (document and page) under each answer, a collapsible "passages the AI used" panel,
          loading and error states, and remember the chat history like ChatGPT does. */}
    </div>
  );
}
