import React, { useEffect, useState } from "react";
import "./App.css";

function App() {
  const [notifications, setNotifications] = useState([]);

  useEffect(() => {
    setNotifications([
      {
        ID: "1",
        Type: "Placement",
        Message: "Apple Inc. hiring",
        Timestamp: "2026-06-04 08:18:16"
      },
      {
        ID: "2",
        Type: "Event",
        Message: "farewell",
        Timestamp: "2026-06-04 18:48:31"
      },
      {
        ID: "3",
        Type: "Result",
        Message: "mid-sem",
        Timestamp: "2026-06-04 15:47:01"
      },
      {
        ID: "4",
        Type: "Placement",
        Message: "Visa Inc. hiring",
        Timestamp: "2026-06-04 19:46:01"
      },
      {
        ID: "5",
        Type: "Placement",
        Message: "Broadcom Inc. hiring",
        Timestamp: "2026-06-04 20:15:46"
      },
      {
        ID: "6",
        Type: "Event",
        Message: "traditional-day",
        Timestamp: "2026-06-04 15:16:31"
      },
      {
        ID: "7",
        Type: "Event",
        Message: "tech-fest",
        Timestamp: "2026-06-04 22:14:31"
      },
      {
        ID: "8",
        Type: "Event",
        Message: "cult-fest",
        Timestamp: "2026-06-05 03:15:16"
      },
      {
        ID: "9",
        Type: "Placement",
        Message: "Advanced Micro Devices Inc. hiring",
        Timestamp: "2026-06-04 22:46:46"
      },
      {
        ID: "10",
        Type: "Placement",
        Message: "Alphabet Inc. Class A hiring",
        Timestamp: "2026-06-04 15:44:01"
      }
    ]);
  }, []);

  return (
    <div className="container">
      <h1>Priority Inbox</h1>

      {notifications.map((notification) => (
        <div
          className={`card ${notification.Type.toLowerCase()}`}
          key={notification.ID}
        >
          <h3>{notification.Type}</h3>
          <p>{notification.Message}</p>
          <small>{notification.Timestamp}</small>
        </div>
      ))}
    </div>
  );
}

export default App;