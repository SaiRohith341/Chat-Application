import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import "./PopUp.css";

export default function PopUp({ onClose }) {
  const navigate = useNavigate();

  // Local state to capture form data
  const [formData, setFormData] = useState({
    username: "",
    fname: "",
    lname: "",
    gender: "",
    dob: "",
  });
  localStorage.setItem("username", formData.username);

     
  // Handle input updates
  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({...prev,[name]: value}));
  };


const handleSave = async (e) => {
  e.preventDefault();

  try {
    const formObject = {
      username: formData.username,
      fname: formData.fname,
      lname: formData.lname,
      gender: formData.gender,
      dob: formData.dob,
    };

    let query = new URLSearchParams(formData).toString();
    console.log('FULL_URL', `http://127.0.0.1:8000/api/shows/?${query}`);

    
    const getResponse = await fetch("http://127.0.0.1:8000/api/shows/")
      .then(res => res.json())
      .then(data => console.log(data));

    // POST request
    const postResponse = await fetch("http://127.0.0.1:8000/api/submit/", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(formObject),
    });

    console.log(formObject, "hello");

    const postResult = await postResponse.json();
    console.log("POST response:", postResult);

    navigate('/profile');   // if everything passes, redirect

  } catch (error) {
    console.log("ERROR:", error);
  }
};


  return (
    <div className="popup-overlay" onClick={onClose}>
      <div
        className="popup"
        onClick={(e) => e.stopPropagation()} // Prevent closing when clicking inside
      >
        <h2 className="popup-title">Create Profile</h2>

        <form className="popup-form" onSubmit={handleSave}>
          <div className="form-group">
            <label htmlFor="username">Username</label>
            <input
              id="username"
              name="username"
              type="text"
              placeholder="Enter your username"
              value={formData.username}
              onChange={handleChange}
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="fname">First Name</label>
            <input
              id="fname"
              name="fname"
              type="text"
              placeholder="Enter your first name"
              value={formData.fname}
              onChange={handleChange}
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="lname">Last Name</label>
            <input
              id="lname"
              name="lname"
              type="text"
              placeholder="Enter your last name"
              value={formData.lname}
              onChange={handleChange}
              required
            />
          </div>

          <div className="form-group gender-group">
            <label className="gender-label">Gender</label>
            <div className="gender-options">
              {["male", "female", "other"].map((g) => (
                <label className="gender-item" key={g}>
                  <input
                    type="radio"
                    name="gender"
                    value={g}
                    checked={formData.gender === g}
                    onChange={handleChange}
                    required
                  />{" "}
                  {g.charAt(0).toUpperCase() + g.slice(1)}
                </label>
              ))}
            </div>
          </div>

          <div className="form-group">
            <label htmlFor="dob">Date of Birth</label>
            <input
              id="dob"
              name="dob"
              type="date"
              value={formData.dob}
              onChange={handleChange}
              required
            />
          </div>

          <div className="popup-actions">
            <button type="submit" className="save-btn">
              Save Profile
            </button>
            <button type="button" className="cancel-btn" onClick={onClose}>
              Cancel
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
