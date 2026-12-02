import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "http://localhost:8000",
});

export const submitTicket = (payload) => api.post("/api/tickets", payload);
export const getTickets = () => api.get("/api/tickets");
