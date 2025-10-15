const deleteBtn = document.getElementById("confirm-delete-btn");
const msgEl = document.getElementById("delete-msg");

deleteBtn.addEventListener("click", async () => {
    msgEl.textContent = "";
    msgEl.style.color = "red";

    // Disable button to prevent double clicks
    deleteBtn.disabled = true;

    try {
        const response = await fetch("http://127.0.0.1:5000/delete", {
            method: "DELETE",
            credentials: "include"
        });

        const data = await response.json();

        if (!response.ok) {
            msgEl.textContent = " * " + (data.message || "An error occurred");
            deleteBtn.disabled = false; // re-enable on error
        } else {
            alert("Account deleted successfully");
            window.location.href = "/";
        }

    } catch (err) {
        msgEl.textContent = " * Failed to connect to server";
        console.error(err);
        deleteBtn.disabled = false; // re-enable on error
    }
});