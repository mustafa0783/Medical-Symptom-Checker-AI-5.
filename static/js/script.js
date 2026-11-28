/**
 * Medical Symptom Checker Chatbot - JavaScript Frontend
 * Handles UI interactions, chat logic, and API calls
 */

// ============================================
// INITIALIZATION
// ============================================

document.addEventListener("DOMContentLoaded", function () {
  initializeApp();
});

function initializeApp() {
  // Load initial data
  loadDiseases();
  loadHealthTips();
  loadEmergencyContacts();

  // Setup event listeners
  setupEventListeners();

  // Add initial welcome message (if needed)
  scrollToBottom();
}

// ============================================
// EVENT LISTENERS
// ============================================

function setupEventListeners() {
  // Sidebar navigation
  document.querySelectorAll(".nav-btn").forEach((btn) => {
    btn.addEventListener("click", function () {
      handleNavigation(this.dataset.section);
    });
  });

  // Chat form
  document.getElementById("chat-form").addEventListener("submit", function (e) {
    e.preventDefault();
    sendMessage();
  });

  // Clear chat button
  document
    .getElementById("clear-chat-btn")
    .addEventListener("click", clearChat);

  // Enter key in input
  document
    .getElementById("symptom-input")
    .addEventListener("keypress", function (e) {
      if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
      }
    });
}

// ============================================
// NAVIGATION HANDLING
// ============================================

function handleNavigation(section) {
  // Hide all sections
  document.querySelectorAll(".content-section").forEach((sec) => {
    sec.classList.remove("active");
  });

  // Remove active from all nav buttons
  document.querySelectorAll(".nav-btn").forEach((btn) => {
    btn.classList.remove("active");
  });

  // Show selected section
  document.getElementById(`${section}-section`).classList.add("active");

  // Mark button as active
  document.querySelector(`[data-section="${section}"]`).classList.add("active");
}

// ============================================
// CHAT FUNCTIONALITY
// ============================================

function sendMessage() {
  const input = document.getElementById("symptom-input");
  const message = input.value.trim();

  if (!message) {
    return;
  }

  // Add user message to chat
  addMessage(message, "user");

  // Clear input
  input.value = "";
  input.focus();

  // Show loading spinner
  showLoadingSpinner();

  // Send to backend
  sendToBackend(message);
}

function addMessage(content, sender) {
  const chatMessages = document.getElementById("chat-messages");
  const messageDiv = document.createElement("div");
  messageDiv.className = `message ${sender}-message`;

  if (sender === "bot" && content.prediction) {
    // This is a prediction response - format it nicely
    messageDiv.className = `message bot-message prediction`;
    messageDiv.innerHTML = formatPredictionResponse(content);
  } else {
    // Regular message
    const messageContent = document.createElement("div");
    messageContent.className = "message-content";
    messageContent.innerHTML = `<p>${escapeHtml(content)}</p>`;

    const messageTime = document.createElement("span");
    messageTime.className = "message-time";
    messageTime.textContent = getCurrentTime();

    messageDiv.appendChild(messageContent);
    messageDiv.appendChild(messageTime);
  }

  chatMessages.appendChild(messageDiv);
  scrollToBottom();

  // Add typing animation for bot messages
  if (sender === "bot") {
    messageDiv.style.opacity = "0.7";
    setTimeout(() => {
      messageDiv.style.opacity = "1";
    }, 100);
  }
}

function formatPredictionResponse(data) {
  if (!data.success) {
    return `
            <div class="message-content">
                <p><strong>HealthBot:</strong> ${escapeHtml(data.message)}</p>
            </div>
            <span class="message-time">${getCurrentTime()}</span>
        `;
  }

  return `
        <div class="prediction-card">
            <h3>💊 ${escapeHtml(data.disease)}
                <span class="confidence-badge">${data.confidence} Match</span>
            </h3>
            
            <div class="prediction-detail">
                <strong>Description:</strong>
                <p>${escapeHtml(data.description)}</p>
            </div>
            
            <div class="prediction-detail">
                <strong>🎯 Matched Symptoms:</strong>
                <p>${escapeHtml(data.matched_symptoms || "N/A")}</p>
            </div>
            
            <div class="prediction-detail">
                <strong>📊 Confidence Score:</strong>
                <p>Matched ${data.matched_count} out of ${data.total_count} symptoms (${data.confidence})</p>
            </div>
            
            <div class="prediction-detail">
                <strong>💊 Treatment:</strong>
                <p>${escapeHtml(data.treatment)}</p>
            </div>
            
            <div class="prediction-warning">
                <strong>⚠️ Warning:</strong>
                <p>${escapeHtml(data.warning)}</p>
            </div>
        </div>
        
        <p style="margin-top: 15px; font-size: 12px; color: #999;">
            ⚠️ Remember: This is an AI-based prediction and NOT a replacement for professional medical advice.
        </p>
        <span class="message-time">${getCurrentTime()}</span>
    `;
}

function sendToBackend(userSymptoms) {
  fetch("/chat", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      message: userSymptoms,
    }),
  })
    .then((response) => response.json())
    .then((data) => {
      hideLoadingSpinner();

      // Format and add response
      data.prediction = true; // Mark as prediction response
      addMessage(data, "bot");
    })
    .catch((error) => {
      hideLoadingSpinner();
      console.error("Error:", error);
      addMessage(
        "Sorry, I encountered an error processing your request. Please try again.",
        "bot",
      );
    });
}

function clearChat() {
  if (confirm("Are you sure you want to clear the chat history?")) {
    document.getElementById("chat-messages").innerHTML = `
            <div class="message bot-message">
                <div class="message-content">
                    <p><strong>HealthBot:</strong> Chat cleared! Hello! 👋 I'm your AI health assistant.</p>
                    <p>Please describe your symptoms in simple words (e.g., "fever, cough, headache").</p>
                </div>
                <span class="message-time">${getCurrentTime()}</span>
            </div>
        `;
    document.getElementById("symptom-input").focus();
  }
}

// ============================================
// LOADING SPINNER
// ============================================

function showLoadingSpinner() {
  document.getElementById("loading-spinner").classList.remove("hidden");
}

function hideLoadingSpinner() {
  document.getElementById("loading-spinner").classList.add("hidden");
}

// ============================================
// DISEASES SECTION
// ============================================

function loadDiseases() {
  fetch("/diseases")
    .then((response) => response.json())
    .then((data) => {
      if (data.success) {
        renderDiseases(data.diseases);
      }
    })
    .catch((error) => console.error("Error loading diseases:", error));
}

function renderDiseases(diseases) {
  const diseasesList = document.getElementById("diseases-list");
  diseasesList.innerHTML = "";

  diseases.forEach((disease) => {
    const card = document.createElement("div");
    card.className = "disease-card";
    card.innerHTML = `
            <h3>🏥 ${escapeHtml(disease.name)}</h3>
            <p>${escapeHtml(disease.description)}</p>
            <div class="symptoms-list">
                ${disease.symptoms
                  .map(
                    (symptom) =>
                      `<span class="symptom-tag">${escapeHtml(symptom)}</span>`,
                  )
                  .join("")}
            </div>
        `;
    diseasesList.appendChild(card);
  });
}

// ============================================
// HEALTH TIPS SECTION
// ============================================

function loadHealthTips() {
  fetch("/health-tips")
    .then((response) => response.json())
    .then((data) => {
      if (data.success) {
        renderHealthTips(data.tips);
      }
    })
    .catch((error) => console.error("Error loading health tips:", error));
}

function renderHealthTips(tips) {
  const tipsList = document.getElementById("tips-list");
  tipsList.innerHTML = "";

  tips.forEach((tip) => {
    const card = document.createElement("div");
    card.className = "tip-card";
    card.innerHTML = `
            <h3>${escapeHtml(tip.title)}</h3>
            <p>${escapeHtml(tip.description)}</p>
        `;
    tipsList.appendChild(card);
  });
}

// ============================================
// EMERGENCY CONTACTS SECTION
// ============================================

function loadEmergencyContacts() {
  fetch("/emergency-contacts")
    .then((response) => response.json())
    .then((data) => {
      if (data.success) {
        renderEmergencyContacts(data.contacts);
      }
    })
    .catch((error) =>
      console.error("Error loading emergency contacts:", error),
    );
}

function renderEmergencyContacts(contacts) {
  const contactsList = document.getElementById("emergency-contacts");
  contactsList.innerHTML = "";

  const items = [
    {
      number: "1122",
      description:
        "Rescue 1122 - Ambulance, Fire, Rescue, Road Accident Emergency",
    },
    {
      number: "115",
      description: "Edhi Ambulance Service",
    },
    {
      number: "1020",
      description: "Chhipa Ambulance Service",
    },
    {
      number: "15",
      description: "Police Emergency",
    },
    {
      number: "16",
      description: "Fire Brigade",
    },
    {
      number: "1166",
      description: "Sehat Tahaffuz Health Helpline",
    },
  ];

  items.forEach((item) => {
    const card = document.createElement("div");
    card.className = "emergency-contact-card";
    card.innerHTML = `
      <div class="number">${escapeHtml(item.number)}</div>
      <div class="description">${escapeHtml(item.description)}</div>
    `;
    contactsList.appendChild(card);
  });
}
// ============================================
// UTILITY FUNCTIONS
// ============================================

function scrollToBottom() {
  const chatMessages = document.getElementById("chat-messages");
  setTimeout(() => {
    chatMessages.scrollTop = chatMessages.scrollHeight;
  }, 100);
}

function getCurrentTime() {
  const now = new Date();
  return now.toLocaleTimeString("en-US", {
    hour: "2-digit",
    minute: "2-digit",
    hour12: true,
  });
}

function escapeHtml(text) {
  const map = {
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#039;",
  };
  return text.replace(/[&<>"']/g, (m) => map[m]);
}

// ============================================
// TYPING ANIMATION (Optional Enhancement)
// ============================================

function typeMessage(element, text, speed = 20) {
  let index = 0;
  element.innerHTML = "";

  function typeCharacter() {
    if (index < text.length) {
      element.innerHTML += text[index];
      index++;
      setTimeout(typeCharacter, speed);
    }
  }

  typeCharacter();
}
