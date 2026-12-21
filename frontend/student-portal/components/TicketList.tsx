"use client";
import { useCallback, useEffect, useState } from "react";

export const API = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";
type Ticket = { ticket_id: string; text: string; location: string; status: string;
  urgency: number; department: string };

export default function TicketList({ only, approve, apiKey = "" }:
  { only?: string; approve?: boolean; apiKey?: string }) {
  const [tickets, setTickets] = useState<Ticket[]>([]);
  const [error, setError] = useState("");

  const load = useCallback(async () => {
    try {
      const res = await fetch(`${API}/api/v1/complaints`);
      if (!res.ok) throw new Error();
      setTickets(await res.json());
      setError("");
    } catch {
      setError("Cannot reach the API. Check that the backend is running.");
    }
  }, []);

  // Polling keeps the skeleton simple; swap for the WebSocket route later.
  useEffect(() => {
    load();
    const timer = setInterval(load, 4000);
    return () => clearInterval(timer);
  }, [load]);

  async function decide(id: string, approved: boolean) {
    const res = await fetch(`${API}/api/v1/supervisor/${id}/approval`, {
      method: "POST", headers: { "Content-Type": "application/json", "X-API-Key": apiKey },
      body: JSON.stringify({ approved }),
    });
    if (!res.ok) window.alert("Not saved. Check the supervisor key.");
    load();
  }

  const shown = tickets.filter((t) => !only || t.status === only);
  return (
    <ul className="mt-4 divide-y">
      {error && <li className="text-red-700">{error}</li>}
      {!error && !shown.length && <li>No tickets here yet.</li>}
      {shown.map((t) => (
        <li key={t.ticket_id} className="py-3">
          <p className="font-medium">{t.text}</p>
          <p className="text-sm text-slate-600">
            {t.location}, {t.department}, urgency {t.urgency}, {t.status.replace("_", " ")}
          </p>
          {approve && (
            <div className="mt-2 flex gap-2">
              <button className="rounded bg-emerald-700 px-3 py-1 text-white"
                onClick={() => decide(t.ticket_id, true)}>Approve</button>
              <button className="rounded border px-3 py-1"
                onClick={() => decide(t.ticket_id, false)}>Reject</button>
            </div>
          )}
        </li>
      ))}
    </ul>
  );
}
