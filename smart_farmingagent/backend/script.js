// backend/script.js
const chatDiv = document.getElementById("chat");
const messageInput = document.getElementById("message");
const sendBtn = document.getElementById("sendBtn");
const regionInput = document.getElementById("region");

function appendMessage(text, cls="bot") {
  const el = document.createElement("div");
  el.className = cls;
  el.innerText = text;
  chatDiv.appendChild(el);
  chatDiv.scrollTop = chatDiv.scrollHeight;
}

sendBtn.addEventListener("click", async () => {
  const msg = messageInput.value.trim();
  const region = regionInput.value.trim() || null;
  if (!msg) return;
  appendMessage(msg, "user");
  messageInput.value = "";

  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ query: msg, region: region })
    });
    if (!res.ok) {
      const d = await res.json().catch(()=>({detail:res.statusText}));
      appendMessage("Error: " + (d.detail || res.statusText), "bot");
      return;
    }
    const data = await res.json();
    appendMessage(data.answer, "bot");
  } catch (err) {
    appendMessage("Network error: " + err.message, "bot");
  }
});

messageInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter") sendBtn.click();
});
