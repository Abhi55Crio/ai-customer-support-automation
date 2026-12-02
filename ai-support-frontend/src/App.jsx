import { useEffect, useState } from "react";
import { getTickets, submitTicket } from "./api";

const emptyForm = {
  customer_name: "",
  customer_email: "",
  subject: "",
  message: "",
};

export default function App() {
  const [form, setForm] = useState(emptyForm);
  const [tickets, setTickets] = useState([]);
  const [filter, setFilter] = useState("ALL");
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");

  const loadTickets = async () => {
    try {
      const response = await getTickets();
      setTickets(response.data);
    } catch {
      setError("Unable to load tickets. Ensure the backend is running.");
    }
  };

  useEffect(() => {
    loadTickets();
    const interval = setInterval(loadTickets, 5000);
    return () => clearInterval(interval);
  }, []);

  const handleChange = (event) => {
    setForm({ ...form, [event.target.name]: event.target.value });
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setSubmitting(true);
    setError("");
    try {
      await submitTicket(form);
      setForm(emptyForm);
      await loadTickets();
    } catch {
      setError("Could not submit ticket.");
    } finally {
      setSubmitting(false);
    }
  };

  const filtered = tickets.filter(
    (ticket) =>
      filter === "ALL" ||
      ticket.status === filter ||
      ticket.category === filter
  );

  const processed = tickets.filter((t) => t.status === "PROCESSED").length;

  return (
    <div className="app">
      <header className="header">
        <h1>AI Customer Support Automation</h1>
        <p>Classify queries, recommend solutions, and generate responses.</p>
      </header>

      <section className="metrics">
        <div className="metric">
          <span>Total tickets</span>
          <strong>{tickets.length}</strong>
        </div>
        <div className="metric">
          <span>Processed</span>
          <strong>{processed}</strong>
        </div>
        <div className="metric">
          <span>Pending</span>
          <strong>{tickets.length - processed}</strong>
        </div>
      </section>

      <main className="layout">
        <section className="panel">
          <h2>New Support Ticket</h2>
          <form onSubmit={handleSubmit}>
            <input name="customer_name" placeholder="Customer name" value={form.customer_name} onChange={handleChange} required />
            <input name="customer_email" type="email" placeholder="Customer email" value={form.customer_email} onChange={handleChange} required />
            <input name="subject" placeholder="Subject" value={form.subject} onChange={handleChange} required />
            <textarea name="message" placeholder="Describe the customer issue" value={form.message} onChange={handleChange} required />
            <button disabled={submitting}>{submitting ? "Submitting..." : "Submit ticket"}</button>
          </form>
          {error && <p className="error">{error}</p>}
        </section>

        <section className="panel">
          <div className="panel-header">
            <h2>Support Queue</h2>
            <select value={filter} onChange={(e) => setFilter(e.target.value)}>
              <option value="ALL">All</option>
              <option value="PENDING">Pending</option>
              <option value="PROCESSED">Processed</option>
              <option value="billing">Billing</option>
              <option value="technical">Technical</option>
              <option value="account">Account</option>
              <option value="shipping">Shipping</option>
              <option value="general">General</option>
            </select>
          </div>

          <div className="tickets">
            {filtered.length === 0 && <p>No tickets found.</p>}
            {filtered.map((ticket) => (
              <article key={ticket.id} className="ticket">
                <div className="ticket-top">
                  <h3>#{ticket.id} — {ticket.subject}</h3>
                  <span className={`badge ${ticket.status.toLowerCase()}`}>{ticket.status}</span>
                </div>
                <p><strong>Customer:</strong> {ticket.customer_name} ({ticket.customer_email})</p>
                <p><strong>Category:</strong> {ticket.category || "Not classified"}</p>
                <p><strong>Priority:</strong> {ticket.priority || "—"}</p>
                <p><strong>Summary:</strong> {ticket.summary || "Waiting for AI processing..."}</p>
                <p><strong>Recommended solution:</strong> {ticket.recommended_solution || "—"}</p>
                <p><strong>AI response:</strong> {ticket.generated_response || "—"}</p>
              </article>
            ))}
          </div>
        </section>
      </main>
    </div>
  );
}
