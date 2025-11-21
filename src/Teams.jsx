import React, { useState } from "react";
import PopUp from "./PopUp";
import "./Teams.css";

export const Teams = () => {
  const [showPopup, setShowPopup] = useState(false);

  return (
    <div className={`teams-container ${showPopup ? "" : ""}`}>
      {/* ====== Header Section ====== */}
      
      {/* ====== Main Section ====== */}
      <main className="main-content">
        <div className="intro-section">
          <img
            src="/chatApp_logo.png"
            alt="ChatApp Logo"
            className="chat-logo"
          />

          <div className="intro-text">
            <h2 className="tagline">💬 Connect Instantly, Chat Effortlessly</h2>
            <p className="description">
              <strong>Chat'S App</strong> is your go-to platform for real time
              communication built for simplicity, speed, and style.  
              Create your own profile, connect with your friends or team,
              and enjoy a seamless chatting experience anytime, anywhere.
            </p>
            <button className="create-btn" onClick={() => setShowPopup(true)}>Create Profile</button>
          </div>
        </div>
      </main>
      
      {showPopup && <PopUp onClose={() => setShowPopup(false)} />}
    </div>
  );
};
