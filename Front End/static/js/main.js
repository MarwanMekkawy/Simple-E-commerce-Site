// cheking for logging status
async function checkLoginStatus() {
      try {
        const response = await fetch("http://127.0.0.1:5000/check", {
          credentials: "include"
        });

        const data = await response.json();
        console.log(data);                                 //logging statu for debug

        if (data.logged_in) {
          localStorage.setItem("username", data.user_name);
          document.getElementById("navbar-logged-in").style.display = "flex";
          document.getElementById("navbar-not-logged-in").style.display = "none";
        } else {
          localStorage.clear();
          document.getElementById("navbar-logged-in").style.display = "none";
          document.getElementById("navbar-not-logged-in").style.display = "flex";
        }

      } catch (err) {
        console.error("Error checking login:", err);
      }
    }
    window.addEventListener("DOMContentLoaded", checkLoginStatus);






// log out button api call
document.getElementById("logoutBtn").addEventListener("click", async () => {
    try {
        const response = await fetch("http://127.0.0.1:5000/logout", {
            method: "GET",
            credentials: "include"
        });

        const data = await response.json();
        if (response.ok) {
            window.location.href = "/";
        }
    } catch (error) {
        console.error("Error:", error);
        alert("Something went wrong while logging out.");
    }
});
