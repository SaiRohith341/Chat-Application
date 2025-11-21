// ProfileHome.jsx
import React, { useState } from "react";
import "./ProfileHome.css";
import { MessageSquare, User, Bell, Users, Plus } from "lucide-react";
import NewChatModal from "./NewChatModal";

export default function ProfileHome() {
  const [isChatModalOpen, setIsChatModalOpen] = useState(false);

  const openChatModal = () => setIsChatModalOpen(true);
  const closeChatModal = () => setIsChatModalOpen(false);

  return (
    <div className="profile-home-container">
      {/* ===== Sidebar ===== */}
      <aside className="sidebar">
        <div className="sidebar-header">
          <img src="/chatApp_logo.png" alt="ChatApp Logo" className="sidebar-logo" />
          <h2 className="app-name">Chat'S App</h2>
        </div>

        <nav className="nav-menu">
          <a className="nav-item active">
            <User size={20} />
            <span>Account</span>
          </a>

          <a className="nav-item">
            <MessageSquare size={20} />
            <span>Chats</span>
          </a>

          <a className="nav-item">
            <Users size={20} />
            <span>Contacts</span>
          </a>

          <a className="nav-item">
            <Bell size={20} />
            <span>Notifications</span>
          </a>
        </nav>
      </aside>

      {/* ===== Main Content ===== */}
      <main className="main-section">
        <header className="main-header">
          <h1>Welcome back</h1>
          <p>Here’s your personalized chat dashboard. Stay connected and chat effortlessly.</p>
        </header>

        {/* Create Chat Button */}
        <div className="action-area">
          <button className="create-chat-btn" onClick={openChatModal}>
            <Plus size={18} />
            Create a New Chat
          </button>
        </div>

        {/* ===== New Chat Modal ===== */}
        {isChatModalOpen && <NewChatModal onClose={closeChatModal} />}

        {/* ===== Info Cards Section ===== */}
        <section className="info-cards">
          <div className="info-card">
            <h3>Recent Chats</h3>
            <p>You have 2 unread messages.</p>
          </div>

          <div className="info-card">
            <h3>New Contacts</h3>
            <p>3 new people added you recently.</p>
          </div>

          <div className="info-card">
            <h3>Notifications</h3>
            <p>All caught up — no new alerts!</p>
          </div>
        </section>
      </main>
    </div>
  );
}
