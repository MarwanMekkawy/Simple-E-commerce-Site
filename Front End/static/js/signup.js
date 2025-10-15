document.getElementById("signupForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  ["usernameError","emailError","passwordError","confirmationError","generalError"].forEach(id => {
    document.getElementById(id).textContent = "";
  });

  const formData = new FormData(e.target);

  try {
    const response = await fetch("http://127.0.0.1:5000/signup", {
      method: "POST",
      body: formData,
      credentials: "include"
    });

    const data = await response.json();

    if (response.ok) {
      alert("Signup successful!");
      window.location.href = "/loginpage";
      return;
    }

    if (data.errors && Array.isArray(data.errors)) {
      data.errors.forEach(errObj => {
        const field = Object.keys(errObj)[0];
        const msg = errObj[field];
        const errEl = document.getElementById(field + "Error");
        if (errEl) errEl.textContent = `* ${msg}`;
      });
      return;
    }

    const msg = (data.message || "").toLowerCase();
    if (msg.includes("username")) document.getElementById("usernameError").textContent = `* ${data.message}`;
    else if (msg.includes("email")) document.getElementById("emailError").textContent = `* ${data.message}`;
    else if (msg.includes("password")) document.getElementById("passwordError").textContent = `* ${data.message}`;
    else document.getElementById("generalError").textContent = `* ${data.message}`;

  } catch (error) {
    document.getElementById("generalError").textContent = "* Server error. Please try again.";
    console.error("Signup error:", error);
  }
});
