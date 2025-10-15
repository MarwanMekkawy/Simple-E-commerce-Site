const apiBase = "http://127.0.0.1:5000";

document.addEventListener("DOMContentLoaded", loadCart);

async function loadCart() {
  const container = document.getElementById("cart-container");
  const totalEl = document.getElementById("total-price");
  const summary = document.getElementById("cart-summary");
  container.innerHTML = "";

  try {
    const response = await fetch(`${apiBase}/cart`, { credentials: "include" });
    const data = await response.json();

    if (!response.ok) {
      container.innerHTML = `
        <div class="alert alert-warning text-center w-75 mx-auto mt-4 shadow-sm">
          ${data.message || "Failed to load cart items."}
        </div>`;
      summary.classList.add("d-none");
      return;
    }

    const cart = data.cart;
    if (!cart.length) {
      container.innerHTML = `
        <div class="alert alert-secondary text-center w-75 mx-auto mt-4 shadow-sm">
          Your cart is empty.
        </div>`;
      summary.classList.add("d-none");
      return;
    }

    let total = 0;
    cart.forEach(item => {
      total += parseFloat(item.price) * item.quantity;
      container.appendChild(createCartCard(item));
    });

    totalEl.textContent = total.toFixed(2);
    summary.classList.remove("d-none");

  } catch (err) {
    console.error(err);
    container.innerHTML = `
      <div class="alert alert-danger text-center w-75 mx-auto mt-4 shadow-sm">
        Failed to connect to server.
      </div>`;
    summary.classList.add("d-none");
  }
}

function createCartCard(item) {
  const col = document.createElement("div");
  col.className = "col-md-6 col-lg-4 col-xl-3";

  col.innerHTML = `
    <div class="cart-card card h-100 shadow-sm border-0">
      ${item.image_url
        ? `<img src="${item.image_url}" class="product-img" alt="${item.name}">`
        : ""}
      <div class="card-body d-flex flex-column">
        <h5 class="card-title fw-semibold text-dark">${item.name}</h5>
        <p class="card-text text-muted small">${item.description || ""}</p>
        <p class="fw-bold mb-1 text-dark">Price: $${parseFloat(item.price).toFixed(2)}</p>
        <p class="text-secondary mb-1 small">Stock: ${item.stock}</p>
        <p class="text-muted mb-3">Quantity: ${item.quantity}</p>

        <button class="btn btn-outline-danger mt-auto rounded-pill remove-btn">
          Remove
        </button>
      </div>
    </div>`;

  const removeBtn = col.querySelector(".remove-btn");
  removeBtn.addEventListener("click", () => removeFromCart(item.product_id, col));

  return col;
}

async function removeFromCart(productId, cardElement) {
  if (!confirm("Remove this item from your cart?")) return;

  try {
    const response = await fetch(`${apiBase}/cart`, {
      method: "DELETE",
      credentials: "include",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ product_id: productId })
    });

    const data = await response.json();
    alert(data.message);

    if (response.ok) {
      cardElement.classList.add("fade-out");
      setTimeout(() => {
        cardElement.remove();
        loadCart();
      }, 300);
    }

  } catch (err) {
    console.error(err);
    alert("Failed to connect to server.");
  }
}


// Clear cart using /cart/clear
document.getElementById("clear-cart").addEventListener("click", async () => {
  if (!confirm("Clear your entire cart?")) return;

  try {
    const response = await fetch(`${apiBase}/cart/clear`, {
      method: "DELETE",
      credentials: "include",
    });

    const data = await response.json();
    alert(data.message || "Cart cleared.");

    if (response.ok) {
      loadCart();
    }

  } catch (err) {
    console.error(err);
    alert("Failed to connect to server.");
  }
});