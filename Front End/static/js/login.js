document.getElementById("loginForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  // Clear previous errors
  document.getElementById("usernameError").textContent = "";
  document.getElementById("passwordError").textContent = "";
  document.getElementById("generalError").textContent = "";

  const formData = new FormData(e.target);

  try {
    const response = await fetch("http://127.0.0.1:5000/login", {
      method: "POST",
      body: formData,
      credentials: "include"
    });

    const data = await response.json();
    console.log("Data from server:", data);

    if (response.ok) {
      localStorage.setItem("username", data.user_name);
      localStorage.setItem("userid", data.user_id)
      window.location.href = "/productspage";
      return;
    }

    const msg = data.message?.toLowerCase() || "";

    if (msg.includes("username")) {
      document.getElementById("usernameError").textContent = `* ${data.message}`;
    }
    else if (msg.includes("password")) {
      document.getElementById("passwordError").textContent = `* ${data.message}`;
    }
    else {
      document.getElementById("generalError").textContent = `* ${data.message}`;
    }

  } catch (error) {
    document.getElementById("generalError").textContent = "* Server error. Please try again.";
    console.error("Error:", error);
  }
});
