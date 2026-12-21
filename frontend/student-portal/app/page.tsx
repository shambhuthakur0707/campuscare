"use client";
import { useState } from "react";
import TicketList, { API } from "../components/TicketList";

export default function Student() {
  const [message, setMessage] = useState("");

  async function send(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const form = e.currentTarget;
    const data = Object.fromEntries(new FormData(form));
    try {
      const res = await fetch(`${API}/api/v1/complaints`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ...data, student_id: "demo-student" }),
      });
      if (!res.ok) throw new Error();
      form.reset();
      setMessage("Complaint sent.");
    } catch {
      setMessage("Not sent. Check the details and that the backend is running.");
    }
  }

  return (
    <>
      <form onSubmit={send} className="grid gap-2">
        <input name="location" required placeholder="Location" className="rounded border p-2" />
        <textarea name="text" required minLength={5} placeholder="What is wrong?"
          className="rounded border p-2" />
        <button className="rounded bg-blue-700 p-2 text-white">Send complaint</button>
        <p role="status">{message}</p>
      </form>
      <TicketList />
    </>
  );
}
