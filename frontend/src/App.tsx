import { useEffect, useState } from "react";
import { api } from "./api";

type Doc = { id: string; title: string };

export default function App() {
  const [health, setHealth] = useState("checking...");
  const [docs, setDocs] = useState<Doc[]>([]);
  const [title, setTitle] = useState("");
  const [content, setContent] = useState("");
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<Doc[] | null>(null);

  const loadDocs = () => api.get("/documents").then(setDocs);

  useEffect(() => {
    api.get("/health").then((d) => setHealth(d.status)).catch(() => setHealth("backend not reachable"));
    loadDocs();
  }, []);

  const addDoc = async () => {
    if (!title || !content) return;
    await api.post("/documents", { title, content });
    setTitle(""); setContent(""); loadDocs();
  };

  const search = async () => {
    if (!query) return;
    setResults(await api.post("/documents/search", { query }));
  };

  const box = { display: "block", width: "100%", padding: 8, marginBottom: 8 };

  return (
    <div style={{ maxWidth: 640, margin: "40px auto", fontFamily: "system-ui", padding: "0 16px" }}>
      <h1>AI App</h1>
      <p>Backend health: <strong>{health}</strong></p>

      <h2 style={{ marginTop: 24 }}>Add a document</h2>
      <input placeholder="Title" value={title} onChange={(e) => setTitle(e.target.value)} style={box} />
      <textarea placeholder="Content" value={content} onChange={(e) => setContent(e.target.value)} style={box} />
      <button onClick={addDoc} style={{ padding: "8px 16px" }}>Add</button>

      <h2 style={{ marginTop: 24 }}>All documents</h2>
      <ul>{docs.map((d) => <li key={d.id}>{d.title}</li>)}</ul>

      <h2 style={{ marginTop: 24 }}>Semantic search</h2>
      <input placeholder="e.g. animals outdoors" value={query} onChange={(e) => setQuery(e.target.value)} style={{ width: "70%", padding: 8 }} />
      <button onClick={search} style={{ padding: "8px 16px", marginLeft: 8 }}>Search</button>
      {results && <ol>{results.map((d) => <li key={d.id}>{d.title}</li>)}</ol>}
    </div>
  );
}
