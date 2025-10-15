const apiBase = "http://127.0.0.1:5000";
document.addEventListener("DOMContentLoaded", loadAllProducts);

async function loadAllProducts() {
  const container = document.getElementById("products-container");
  container.innerHTML = "";

  try {
    const response = await fetch(`${apiBase}/products`, {
      credentials: "include"
    });
    const data = await response.json();

    if (!response.ok) {
      container.innerHTML = `
        <div class="alert text-center w-75 mx-auto mt-4">
          ${data.message || "Failed to load products."}
        </div>`;
      return;
    }

    const products = data.products;
    if (!products.length) {
      container.innerHTML = `
        <div class="alert text-center w-75 mx-auto mt-4">
          No products available.
        </div>`;
      return;
    }

    const row = document.createElement("div");
    row.className = "row g-4 justify-content-start";
    products.forEach(prod => row.appendChild(createProductCard(prod)));
    container.appendChild(row);

  } catch (err) {
    console.error(err);
    container.innerHTML = `
      <div class="alert text-center w-75 mx-auto mt-4">
        Failed to connect to server.
      </div>`;
  }
}

function createProductCard(product) {
  const col = document.createElement("div");
  col.className = "col-md-4 col-lg-3";

  col.innerHTML = `
    <div class="card h-100">
      ${product.image_url
        ? `<img src="${product.image_url}" class="product-img" alt="${product.name}">`
        : ""}
      <div class="card-body d-flex flex-column">
        <h5 class="card-title fw-semibold">${product.name}</h5>
        <p class="card-text">${product.description || ""}</p>
        <p class="fw-bold mb-2">Price: $${parseFloat(product.price).toFixed(2)}</p>
        <p class="text-white-50 mb-3">Stock: ${product.stock}</p>

        <div class="d-flex align-items-center gap-2 mt-auto">
          <input type="number" class="form-control form-control-sm quantity-input"
                 min="0" step="1" value="1" style="width: 80px;">
          <button class="btn btn-purple rounded-pill add-to-cart-btn">
            Add to Cart
          </button>
        </div>
      </div>
    </div>`;

  // Add event listener to button
  const btn = col.querySelector(".add-to-cart-btn");
  const qtyInput = col.querySelector(".quantity-input");

  btn.addEventListener("click", async () => {
    const quantity = parseInt(qtyInput.value, 10);

    if (isNaN(quantity) || quantity <= 0) {
      alert("Please enter a valid quantity greater than 0.");
      return;
    }

    try {
      const response = await fetch(`${apiBase}/cart`, {
        method: "POST",
        credentials: "include",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          product_id: product.id,
          product_quantity: quantity
        })
      });

      const data = await response.json();
      alert(data.message || "Something went wrong.");

    } catch (err) {
      console.error(err);
      alert("Failed to connect to server.");
    }
  });

  return col;
}
