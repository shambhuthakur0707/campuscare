import TicketList from "../components/TicketList";

export default function Technician() {
  return <><h1 className="text-xl font-bold">Assigned work</h1><TicketList only="assigned" /></>;
}
