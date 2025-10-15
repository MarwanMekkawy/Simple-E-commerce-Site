const apiBase = "http://127.0.0.1:5000";

async function searchProduct() {
  const input = document.getElementById("searchInput");
  const query = input.value.trim();
  const resultContainer = document.getElementById("search-result");
  const resultsHeader = document.getElementById("results-header");

  resultContainer.innerHTML = "";
  resultsHeader.classList.add("d-none");

  if (!query) {
    resultContainer.innerHTML = `
      <div class="alert text-center w-75 mx-auto mt-4">
        Please enter a product name.
      </div>`;
    return;
  }

  try {
    const response = await fetch(`${apiBase}/product/${encodeURIComponent(query)}`, {
      credentials: "include"
    });
    const data = await response.json();

    if (!response.ok) {
      resultContainer.innerHTML = `
        <div class="alert text-center w-75 mx-auto mt-4">
          ${data.message || "Product not found"}
        </div>`;
      return;
    }

    const products = data.products;
    if (!products.length) {
      resultContainer.innerHTML = `
        <div class="alert text-center w-75 mx-auto mt-4">
          No products found.
        </div>`;
      return;
    }

    resultsHeader.classList.remove("d-none");
    const row = document.createElement("div");
    row.className = "row g-4 justify-content-start";
    products.forEach(prod => row.appendChild(createProductCard(prod)));
    resultContainer.appendChild(row);

  } catch (err) {
    console.error(err);
    resultContainer.innerHTML = `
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

  // Wire up "Add to Cart" button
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
