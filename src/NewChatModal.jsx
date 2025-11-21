// NewChatModal.jsx
import React, { useState } from "react";
import { useNavigate } from "react-router-dom";   //  ADD THIS
import "./NewChatModal.css";
import formData from "./PopUp";


export default function NewChatModal({ onClose }) {
  const navigate = useNavigate();                //  ADD THIS

  const [step, setStep] = useState("choose");
  const [search, setSearch] = useState("");
  const [selectedContact, setSelectedContact] = useState(null);
  const [groupName, setGroupName] = useState("");
  const [groupMembers, setGroupMembers] = useState([]);
// get existing array from localStorage
let contacts = JSON.parse(localStorage.getItem("contacts")) || [];
// get new username from input (example)
const username = localStorage.getItem("username");
// add only if not duplicate
if (username && !contacts.includes(username)) {
  contacts.push(username);
}

// save updated array back to localStorage
localStorage.setItem("contacts", JSON.stringify(contacts));

console.log(contacts);





  const filteredContacts = contacts.filter((c) =>
    c.toLowerCase().includes(search.toLowerCase())
  );

  const toggleMember = (name) => {
    setGroupMembers((prev) =>
      prev.includes(name) ? prev.filter((m) => m !== name) : [...prev, name]
    );
  };

  // Navigate to chat window
  const handleStartChat = () => {
    if (!selectedContact) return;

    const encodedName = encodeURIComponent(selectedContact);

    navigate(`/chat/${encodedName}`);   // Navigate to Chat Window
    onClose();                          // Close modal
  };

  const handleCreateGroup = () => {
    if (!groupName) return alert("Please enter a group name.");
    if (groupMembers.length < 2)
      return alert("Select at least 2 members to create a group.");

    const encodedGroup = encodeURIComponent(groupName);

    // Navigate to the group chat window
    navigate(`/chat/group/${encodedGroup}`);

    onClose();
  };

  return (
    <div className="chatmodal-overlay" onClick={onClose}>
      <div className="chatmodal" onClick={(e) => e.stopPropagation()}>

        <h2 className="modal-title">Create a New Chat</h2>

     
        {step === "choose" && (
          <div className="choose-container">
            <button className="type-btn" onClick={() => setStep("individual")}>
              Start 1-on-1 Chat
            </button>
            <button className="type-btn" onClick={() => setStep("group")}>
              Create Group Chat
            </button>
          </div>
        )}

      
        {step === "individual" && (
          <div className="individual-container">
            <input
              type="text"
              placeholder="Search contact..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              className="search-input"
            />

            <div className="contact-list">
              {filteredContacts.map((name) => (
                <div
                  key={name}
                  className={`contact-item ${
                    selectedContact === name ? "selected" : ""
                  }`}
                  onClick={() => setSelectedContact(name)}
                >
                  {name}
                </div>
              ))}
            </div>

            <div className="modal-actions">
              <button className="cancel-btn" onClick={onClose}>
                Cancel
              </button>

              <button
                className="save-btn"
                disabled={!selectedContact}
                onClick={handleStartChat}  
              >
                Start Chat
              </button>
            </div>
          </div>
        )}

      
        {step === "group" && (
          <div className="group-container">
            <label>Group Name</label>
            <input
              type="text"
              className="group-input"
              placeholder="Enter group name"
              value={groupName}
              onChange={(e) => setGroupName(e.target.value)}
            />

            <label>Add Members</label>
            <div className="group-list">
              {contacts.map((name) => (
                <label key={name} className="group-item">
                  <input
                    type="checkbox"
                    checked={groupMembers.includes(name)}
                    onChange={() => toggleMember(name)}
                  />
                  <span>{name}</span>
                </label>
              ))}
            </div>

            <div className="modal-actions">
              <button className="cancel-btn" onClick={onClose}>
                Cancel
              </button>

              <button className="save-btn" onClick={handleCreateGroup}>
                Create Group
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
