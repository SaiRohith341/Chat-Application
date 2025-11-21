// ChatWindow.jsx
import React, { useState } from "react";
import { useParams } from "react-router-dom";
import "./ChatWindow.css";

export default function ChatWindow() {
  const { chatId } = useParams(); // Get the contact or group name from route
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");

  const handleSend = () => {
    if (!input.trim()) return;
    setMessages([...messages, { sender: "You", text: input }]);
    setInput("");
  };

  return (
    <div className="chat-window-container">
      {/* ===== Header ===== */}
      <header className="chat-header">
        <h2>{decodeURIComponent(chatId)}</h2>
        <p>Online</p>
      </header>

      {/* ===== Messages Area ===== */}
      <div className="chat-messages">
        {messages.map((msg, idx) => (
          <div
            key={idx}
            className={`chat-message ${
              msg.sender === "You" ? "sent" : "received"
            }`}
          >
            <span>{msg.text}</span>
          </div>
        ))}
      </div>

      {/* ===== Input Area ===== */}
      <div className="chat-input-area">
        <input
          type="text"
          placeholder="Type a message..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleSend()}
        />
        <button onClick={handleSend}>Send</button>
      </div>
    </div>
  );
}
