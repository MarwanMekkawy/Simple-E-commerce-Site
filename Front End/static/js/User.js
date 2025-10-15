const apiBase = "http://127.0.0.1:5000"; // backend endpoint

async function updateField(endpoint, payload, msgElId) {
  const msgEl = document.getElementById(msgElId);
  msgEl.textContent = "";
  msgEl.style.color = "red";

  try {
    const response = await fetch(`${apiBase}${endpoint}`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      credentials: "include",
      body: JSON.stringify(payload)
    });

    const data = await response.json();
    if (!response.ok) {
      msgEl.textContent = " * " + (data.message || "An error occurred");
    } else {
      msgEl.style.color = "green";
      msgEl.textContent = " * " + (data.message || "Success");
      // Clear relevant inputs
      Object.keys(payload).forEach(key => {
        const el = document.getElementById(key);
        if(el) el.value = "";
      });
    }
  } catch (err) {
    msgEl.textContent = " * Failed to connect to server";
    console.error(err);
  }
}

// Username
document.getElementById("update-username-btn").addEventListener("click", () => {
  const new_username = document.getElementById("new-username").value.trim();
  const password = document.getElementById("username-password").value.trim();
  updateField("/edit/username", { new_name: new_username, password }, "username-msg");
});

// Email
document.getElementById("update-email-btn").addEventListener("click", () => {
  const new_email = document.getElementById("new-email").value.trim();
  const password = document.getElementById("email-password").value.trim();
  updateField("/edit/email", { new_email, password }, "email-msg");
});

// Password
document.getElementById("update-password-btn").addEventListener("click", () => {
  const old_password = document.getElementById("old-password").value.trim();
  const new_password = document.getElementById("new-password").value.trim();
  const confirm_password = document.getElementById("confirm-password").value.trim();
  updateField("/edit/password", { old_password, new_password, confirm_password }, "password-msg");
});