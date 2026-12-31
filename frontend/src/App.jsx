import { useState } from "react";
import Dashboard from "./pages/Dashboard.jsx";
import TextScanner from "./pages/TextScanner.jsx";
import Moderation from "./pages/Moderation.jsx";
import Reports from "./pages/Reports.jsx";
import Settings from "./pages/Settings.jsx";

const pages = { Dashboard, TextScanner, Moderation, Reports, Settings };

export default function App() {
  const [name, setName] = useState("Dashboard");
  const Page = pages[name];
  return (
    <main style={{ fontFamily: "sans-serif", padding: 24 }}>
      <h1>FilterLens</h1>
      <nav>
        {Object.keys(pages).map((p) => (
          <button key={p} onClick={() => setName(p)}>{p}</button>
        ))}
      </nav>
      <Page />
    </main>
  );
}
