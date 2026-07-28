import axios from "axios";
import { FormEvent, useState } from "react";
import ReactMarkdown from "react-markdown";

type Message = {
  role: "user" | "assistant";
  content: string;
};

const apiBaseUrl = import.meta.env.VITE_API_BASE_URL ?? "http://127.0.0.1:8000";

export default function App() {
  const [messages, setMessages] = useState<Message[]>([
    {
      role: "assistant",
      content: "Hi, I am ReadersHub AI. Ask me what you want to learn today.",
    },
  ]);
  const [input, setInput] = useState("");
  const [isLoading, setIsLoading] = useState(false);

  async function sendMessage(event: FormEvent) {
    event.preventDefault();
    const text = input.trim();
    if (!text || isLoading) return;

    setInput("");
    setMessages((current) => [...current, { role: "user", content: text }]);
    setIsLoading(true);

    try {
      const response = await axios.post(`${apiBaseUrl}/api/chat`, {
        message: text,
      });
      setMessages((current) => [
        ...current,
        { role: "assistant", content: response.data.answer },
      ]);
    } catch {
      setMessages((current) => [
        ...current,
        {
          role: "assistant",
          content: "I could not reach the ReadersHub AI backend yet.",
        },
      ]);
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <main className="app-shell">
      <section className="chat-panel" aria-label="ReadersHub AI chat">
        <header className="chat-header">
          <div>
            <h1>ReadersHub AI</h1>
            <p>AI librarian and reading companion</p>
          </div>
        </header>

        <div className="message-list">
          {messages.map((message, index) => (
            <article className={`message ${message.role}`} key={index}>
              <ReactMarkdown>{message.content}</ReactMarkdown>
            </article>
          ))}
          {isLoading && <article className="message assistant">Thinking...</article>}
        </div>

        <form className="composer" onSubmit={sendMessage}>
          <input
            aria-label="Ask ReadersHub AI"
            onChange={(event) => setInput(event.target.value)}
            placeholder="Ask about Python, AI, data science..."
            value={input}
          />
          <button disabled={isLoading} type="submit">
            Send
          </button>
        </form>
      </section>
    </main>
  );
}

