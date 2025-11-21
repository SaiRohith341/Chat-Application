// App.jsx
import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import { Teams } from "./Teams";
import PopUp from "./PopUp";
import ProfileHome from "./ProfileHome";
import NewChatModal from "./NewChatModal";
import ChatWindow from "./ChatWindow"

export default function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Teams />} />
        <Route path="/popup" element={<PopUp />} />
        <Route path="/profile" element={<ProfileHome />} />
        <Route path="/chat/:chatId" element={<ChatWindow />} />
      </Routes>
    </Router>
  );
}
