import React, { useState } from "react";

function App() {
  const [voucher, setVoucher] = useState("");
  const [status, setStatus] = useState("");

  const verifyVoucher = async () => {
    const res = await fetch("http://localhost:8000/verify", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ voucher }),
    });
    const data = await res.json();
    setStatus(data.valid ? "Access Granted ✅" : "Invalid ❌");
  };

  return (
    <div style={{ padding: 20 }}>
      <h1>Aenzbi Kit Network Manager</h1>
      <input
        value={voucher}
        onChange={(e) => setVoucher(e.target.value)}
        placeholder="Enter voucher"
      />
      <button onClick={verifyVoucher}>Verify</button>
      <p>{status}</p>
    </div>
  );
}

export default App;
