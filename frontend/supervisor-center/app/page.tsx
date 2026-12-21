"use client";
import { useState } from "react";
import TicketList from "../components/TicketList";

export default function Supervisor() {
  const [key, setKey] = useState("");
  return (
    <>
      <h1 className="text-xl font-bold">Waiting for approval</h1>
      <input type="password" value={key} onChange={(e) => setKey(e.target.value)}
        placeholder="Supervisor key" className="mt-2 rounded border p-2" />
      <TicketList only="pending_approval" approve apiKey={key} />
    </>
  );
}
