import "./globals.css";

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <header className="border-b p-4 font-bold">CampusCare supervisor center</header>
        <main className="mx-auto max-w-2xl p-4">{children}</main>
      </body>
    </html>
  );
}
