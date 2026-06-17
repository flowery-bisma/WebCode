// ===========================
// MOCK DATABASE
// ===========================

const products = [
  {
    id: 1,
    name: "Embroidered Linen Saree",
    category: "fabric",
    price: 3500,
    originalPrice: 5000,
    image: "pics/1.png",
    isNew: true,
    isOnSale: true,
    description: "Beautiful hand-embroidered linen saree with traditional patterns.",
    color: "linen",
    availableSizes: ["S", "M", "L"],
  },
  {
    id: 2,
    name: "Printed Cotton Fabric",
    category: "fabric",
    price: 1200,
    originalPrice: 1800,
    image: "pics/2.png",
    isNew: false,
    isOnSale: true,
    description: "High-quality printed cotton fabric for custom designs.",
    color: "cotton",
    availableSizes: ["S", "M"],
  },
  {
    id: 3,
    name: "Silk Dupatta",
    category: "fabric",
    price: 2200,
    originalPrice: 3500,
    image: "pics/3.png",
    isNew: true,
    isOnSale: true,
    description: "Premium quality silk dupatta with intricate embroidery.",
    color: "silk",
    availableSizes: ["S", "L"],
  },
  {
    id: 4,
    name: "Unstitched Lawn Suit",
    category: "fabric",
    price: 1500,
    originalPrice: 2200,
    image: "pics/4.png",
    isNew: false,
    isOnSale: true,
    description: "Elegant unstitched lawn suit perfect for summer.",
    color: "lawn",
    availableSizes: ["M", "L"],
  },
  {
    id: 5,
    name: "Pastel Khaddar Shirt",
    category: "ready-to-wear",
    price: 2800,
    originalPrice: 3900,
    image: "pics/5.png",
    isNew: true,
    isOnSale: false,
    description: "Comfortable khaddar shirt in pastel shades.",
    color: "khaddar",
    availableSizes: ["S", "M"],
  },
  {
    id: 6,
    name: "Designer Pret Frock",
    category: "ready-to-wear",
    price: 4500,
    originalPrice: 0,
    image: "pics/6.png",
    isNew: false,
    isOnSale: false,
    description: "Stunning ready-to-wear designer frock.",
    color: "designer",
    availableSizes: ["L"],
  },
  {
    id: 7,
    name: "Classic Black Kurta",
    category: "ready-to-wear",
    price: 3200,
    originalPrice: 4500,
    image: "pics/7.png",
    isNew: false,
    isOnSale: true,
    description: "Timeless black kurta in premium fabric.",
    color: "black",
    availableSizes: ["S", "M", "L"],
  },
  {
    id: 8,
    name: "Embroidered Neckline Shirt",
    category: "ready-to-wear",
    price: 3500,
    originalPrice: 4800,
    image: "pics/8.png",
    isNew: true,
    isOnSale: true,
    description: "Elegant shirt with intricate neckline embroidery.",
    color: "embroidered",
    availableSizes: ["M", "L"],
  },
  {
    id: 9,
    name: "Floral Chiffon Dupatta",
    category: "new-in",
    price: 1800,
    originalPrice: 2500,
    image: "pics/9.png",
    isNew: true,
    isOnSale: false,
    description: "New arrival: Beautiful floral chiffon dupatta.",
    color: "floral",
    availableSizes: ["S"],
  },
  {
    id: 10,
    name: "Lawn Lawn Print Three Piece",
    category: "new-in",
    price: 3000,
    originalPrice: 4200,
    image: "pics/10.png",
    isNew: true,
    isOnSale: false,
    description: "Latest three-piece lawn suit with modern prints.",
    color: "lawn",
    availableSizes: ["M", "L"],
  },
  {
    id: 11,
    name: "Minimalist Cotton Saree",
    category: "new-in",
    price: 2400,
    originalPrice: 3200,
    image: "pics/11.png",
    isNew: true,
    isOnSale: false,
    description: "Contemporary minimalist cotton saree.",
    color: "cotton",
    availableSizes: ["S", "M"],
  },
  {
    id: 12,
    name: "Summer Pret Collection",
    category: "new-in",
    price: 3800,
    originalPrice: 5200,
    image: "pics/12.png",
    isNew: true,
    isOnSale: false,
    description: "Exclusive summer pre-order collection.",
    color: "summer",
    availableSizes: ["L"],
  },
  {
    id: 13,
    name: "Sale: Printed Khaddar",
    category: "sale",
    price: 1200,
    originalPrice: 2500,
    image: "pics/13.png",
    isNew: false,
    isOnSale: true,
    description: "Massive discount on printed khaddar.",
    color: "khaddar",
    availableSizes: ["S", "M"],
  },
  {
    id: 14,
    name: "Sale: Embroidered Lawn",
    category: "sale",
    price: 1500,
    originalPrice: 3000,
    image: "pics/14.png",
    isNew: false,
    isOnSale: true,
    description: "Heavily discounted embroidered lawn suits.",
    color: "embroidered",
    availableSizes: ["M", "L"],
  },
  {
    id: 15,
    name: "Sale: Designer Fusion",
    category: "sale",
    price: 2800,
    originalPrice: 6000,
    image: "pics/15.png",
    isNew: false,
    isOnSale: true,
    description: "Clearance sale on designer fusion wear.",
    color: "designer",
    availableSizes: ["L"],
  },
  {
    id: 16,
    name: "Sale: Luxury Silk",
    category: "sale",
    price: 3500,
    originalPrice: 8000,
    image: "pics/16.png",
    isNew: false,
    isOnSale: true,
    description: "Unbelievable price on luxury silk collection.",
    color: "silk",
    availableSizes: ["L"],
  },
  {
    id: 17,
    name: "Street Style Kurta",
    category: "instakhaadi",
    price: 2900,
    originalPrice: 3800,
    image: "pics/17.png",
    isNew: false,
    isOnSale: false,
    description: "Instagram-worthy street style kurta.",
    color: "street",
    availableSizes: ["M", "L"],
  },
  {
    id: 18,
    name: "Boho Chic Ensemble",
    category: "instakhaadi",
    price: 3400,
    originalPrice: 0,
    image: "pics/18.png",
    isNew: true,
    isOnSale: false,
    description: "Trendy boho-inspired ensemble.",
    color: "boho",
    availableSizes: ["S", "L"],
  },
  {
    id: 19,
    name: "Monochrome Print Suit",
    category: "instakhaadi",
    price: 4200,
    originalPrice: 5500,
    image: "pics/19.png",
    isNew: false,
    isOnSale: false,
    description: "Statement monochrome print three-piece suit.",
    color: "monochrome",
    availableSizes: ["L"],
  },
  {
    id: 20,
    name: "Minimalist White Ensemble",
    category: "instakhaadi",
    price: 3600,
    originalPrice: 4900,
    image: "pics/20.png",
    isNew: true,
    isOnSale: false,
    description: "Chic minimalist white collection.",
    color: "white",
    availableSizes: ["S", "M", "L"],
  },
]

// ===========================
// UTILITY FUNCTIONS
// ===========================

function getCurrentPage() {
  const filename = window.location.pathname.split("/").pop() || "index.html"
  return filename.replace(".html", "")
}

function getQueryParam(param) {
  const urlParams = new URLSearchParams(window.location.search)
  return urlParams.get(param)
}

function filterProductsByCategory(category) {
  if (category === "home") return products.slice(0, 6)
  if (category === "new-in") return products.filter((p) => p.isNew).slice(0, 12)
  if (category === "sale") return products.filter((p) => p.isOnSale).slice(0, 12)
  return products.filter((p) => p.category === category)
}

function searchProducts(query) {
  const lowerQuery = query.toLowerCase()
  return products.filter(
    (p) => p.name.toLowerCase().includes(lowerQuery) || p.description.toLowerCase().includes(lowerQuery),
  )
}

function filterProducts(products, filters) {
  let filtered = [...products]

  if (filters.minPrice) {
    filtered = filtered.filter((p) => p.price >= filters.minPrice)
  }

  if (filters.maxPrice) {
    filtered = filtered.filter((p) => p.price <= filters.maxPrice)
  }

  if (filters.colors && filters.colors.length > 0) {
    filtered = filtered.filter((p) => filters.colors.includes(p.color))
  }

  if (filters.sizes && filters.sizes.length > 0) {
    filtered = filtered.filter((p) => filters.sizes.some((size) => p.availableSizes?.includes(size)))
  }

  return filtered
}

function formatPrice(price) {
  return `PKR ${price.toLocaleString("en-PK")}`
}

function calculateDiscount(original, current) {
  if (!original || original === 0) return null
  return Math.round(((original - current) / original) * 100)
}

// ===========================
// PRODUCT RENDERING
// ===========================

function createProductCard(product) {
  const card = document.createElement("div")
  card.className = "product-card"
  card.onclick = () => (window.location.href = `product-detail.html?id=${product.id}`)

  const discount = calculateDiscount(product.originalPrice, product.price)

  card.innerHTML = `
    <div class="product-card__image-wrapper">
      <img src="${product.image}" alt="${product.name}" class="product-card__image" />
      ${
        product.isNew
          ? '<span class="product-card__badge">New</span>'
          : product.isOnSale
            ? '<span class="product-card__badge">Sale</span>'
            : ""
      }
    </div>
    <h3 class="product-card__name">${product.name}</h3>
    <div class="product-card__price-wrapper">
      <span class="product-card__price">${formatPrice(product.price)}</span>
      ${
        product.originalPrice && product.originalPrice > 0
          ? `
        <span class="product-card__original-price">${formatPrice(product.originalPrice)}</span>
        ${discount ? `<span class="product-card__discount">-${discount}%</span>` : ""}
      `
          : ""
      }
    </div>
    <button class="btn btn--primary btn--sm btn--block" onclick="addToCart(${product.id}, event)">
      Add to Bag
    </button>
  `

  return card
}

function renderProductGrid(products, containerId) {
  const container = document.getElementById(containerId)
  if (!container) return

  container.innerHTML = ""
  products.forEach((product) => {
    container.appendChild(createProductCard(product))
  })
}

// ===========================
// CART FUNCTIONS
// ===========================

function getCart() {
  const cart = localStorage.getItem("cart")
  return cart ? JSON.parse(cart) : []
}

function saveCart(cart) {
  localStorage.setItem("cart", JSON.stringify(cart))
  updateCartCount()
}

function addToCart(productId, event) {
  event.stopPropagation()
  const cart = getCart()
  cart.push(productId)
  saveCart(cart)

  // Show feedback
  const btn = event.target
  const originalText = btn.textContent
  btn.textContent = "Added!"
  btn.style.backgroundColor = "var(--color-accent)"
  setTimeout(() => {
    btn.textContent = originalText
    btn.style.backgroundColor = ""
  }, 1500)
}

function removeFromCart(productId) {
  const cart = getCart()
  const index = cart.indexOf(productId)
  if (index > -1) {
    cart.splice(index, 1)
  }
  saveCart(cart)
  renderCart()
}

function updateCartCount() {
  const cartCount = document.getElementById("cart-count")
  if (cartCount) {
    const count = getCart().length
    cartCount.textContent = count
    cartCount.style.display = count > 0 ? "flex" : "none"
  }
}

function renderCart() {
  const cartContainer = document.getElementById("cart-items")
  const cartSummary = document.getElementById("cart-summary")

  if (!cartContainer) return

  const cart = getCart()
  const cartItems = []
  let subtotal = 0

  cart.forEach((productId) => {
    const product = products.find((p) => p.id === productId)
    if (product) {
      const existing = cartItems.find((item) => item.id === product.id)
      if (existing) {
        existing.quantity += 1
      } else {
        cartItems.push({ ...product, quantity: 1 })
      }
      subtotal += product.price
    }
  })

  if (cartItems.length === 0) {
    cartContainer.innerHTML = `
      <div class="cart__empty">
        <p class="cart__empty-message">Your cart is empty</p>
        <a href="index.html" class="btn btn--primary">Continue Shopping</a>
      </div>
    `
    if (cartSummary) {
      cartSummary.style.display = "none"
    }
    return
  }

  cartContainer.innerHTML = ""
  cartItems.forEach((item) => {
    const itemHTML = document.createElement("div")
    itemHTML.className = "cart__item"
    itemHTML.innerHTML = `
      <img src="${item.image}" alt="${item.name}" class="cart__item-image" />
      <div class="cart__item-details">
        <h3 class="cart__item-name">${item.name}</h3>
        <p class="cart__item-price">${formatPrice(item.price)} x ${item.quantity}</p>
        <button class="cart__item-remove" onclick="removeFromCart(${item.id})">Remove</button>
      </div>
    `
    cartContainer.appendChild(itemHTML)
  })

  // Update summary
  if (cartSummary) {
    const tax = subtotal * 0.17
    const total = subtotal + tax

    cartSummary.innerHTML = `
      <h3 class="cart__summary-title">Order Summary</h3>
      <div class="cart__summary-row">
        <span>Subtotal:</span>
        <span>${formatPrice(subtotal)}</span>
      </div>
      <div class="cart__summary-row">
        <span>Tax (17%):</span>
        <span>${formatPrice(tax)}</span>
      </div>
      <div class="cart__summary-total">
        <span>Total:</span>
        <span>${formatPrice(total)}</span>
      </div>
      <button class="btn btn--accent btn--block cart__checkout-btn">Proceed to Checkout</button>
    `
  }
}

// ===========================
// NAVIGATION & HEADER
// ===========================

function initHeader() {
  const hamburger = document.getElementById("hamburger")
  const mobileMenu = document.getElementById("mobile-menu")
  const cartIcon = document.getElementById("cart-icon")

  if (hamburger) {
    hamburger.addEventListener("click", () => {
      hamburger.classList.toggle("active")
      mobileMenu.classList.toggle("active")
    })
  }

  if (cartIcon) {
    cartIcon.addEventListener("click", () => {
      window.location.href = "cart.html"
    })
  }

  // Close mobile menu when link is clicked
  const mobileLinks = document.querySelectorAll(".header__mobile-menu-link")
  mobileLinks.forEach((link) => {
    link.addEventListener("click", () => {
      if (hamburger) hamburger.classList.remove("active")
      if (mobileMenu) mobileMenu.classList.remove("active")
    })
  })

  updateCartCount()
}

// ===========================
// HERO SLIDER
// ===========================

function initHeroSlider() {
  const slides = document.querySelectorAll(".hero__slide")
  const dots = document.querySelectorAll(".hero__dot")

  if (slides.length === 0) return

  let currentSlide = 0

  function showSlide(n) {
    slides.forEach((slide) => slide.classList.remove("active"))
    dots.forEach((dot) => dot.classList.remove("active"))

    slides[n].classList.add("active")
    dots[n].classList.add("active")
  }

  function nextSlide() {
    currentSlide = (currentSlide + 1) % slides.length
    showSlide(currentSlide)
  }

  dots.forEach((dot, index) => {
    dot.addEventListener("click", () => {
      currentSlide = index
      showSlide(currentSlide)
    })
  })

  // Auto-rotate every 5 seconds
  setInterval(nextSlide, 5000)

  // Show first slide
  showSlide(0)
}

// ===========================
// FILTERS INITIALIZATION
// ===========================

function initFilters() {
  const priceRange = document.getElementById("price-range")
  const priceValue = document.getElementById("price-value")
  const colorFilters = document.querySelectorAll(".filter__checkbox")
  const sizeFilters = document.querySelectorAll(".filter__size-btn")

  if (priceRange) {
    priceRange.addEventListener("input", applyFilters)
    if (priceValue) priceValue.textContent = priceRange.value
  }

  colorFilters.forEach((checkbox) => {
    checkbox.addEventListener("change", applyFilters)
  })

  sizeFilters.forEach((btn) => {
    btn.addEventListener("click", () => {
      btn.classList.toggle("active")
      applyFilters()
    })
  })
}

function applyFilters() {
  const currentPage = getCurrentPage()
  const categoryProducts = filterProductsByCategory(currentPage)

  const priceRange = document.getElementById("price-range")
  const colorCheckboxes = document.querySelectorAll(".filter__checkbox:checked")
  const activeSizes = document.querySelectorAll(".filter__size-btn.active")

  const filters = {
    maxPrice: priceRange ? Number(priceRange.value) : 10000,
    colors: Array.from(colorCheckboxes).map((c) => c.value),
    sizes: Array.from(activeSizes).map((btn) => btn.dataset.size),
  }

  const filtered = filterProducts(categoryProducts, filters)
  renderProductGrid(filtered, "products-grid")
}

// ===========================
// SEARCH INITIALIZATION
// ===========================

function initSearch() {
  const searchInput = document.getElementById("search-input")
  const searchBtn = document.getElementById("search-btn")

  if (searchInput && searchBtn) {
    searchBtn.addEventListener("click", performSearch)
    searchInput.addEventListener("keypress", (e) => {
      if (e.key === "Enter") performSearch()
    })
  }
}

function performSearch() {
  const searchInput = document.getElementById("search-input")
  const query = searchInput.value.trim()

  if (!query) {
    alert("Please enter a search query")
    return
  }

  const results = searchProducts(query)
  if (results.length === 0) {
    document.getElementById("products-grid").innerHTML =
      '<p style="grid-column: 1/-1; text-align: center; padding: 40px; color: #999;">No products found matching your search.</p>'
    return
  }

  renderProductGrid(results, "products-grid")
}

// ===========================
// PAGE INITIALIZATION
// ===========================

document.addEventListener("DOMContentLoaded", () => {
  initHeader()
  initHeroSlider()
  initSearch()
  initFilters()

  const currentPage = getCurrentPage()

  // Render products on category pages
  if (currentPage === "index") {
    const newArrivals = filterProductsByCategory("home")
    renderProductGrid(newArrivals, "products-grid")
  } else if (["fabric", "ready-to-wear", "new-in", "sale"].includes(currentPage)) {
    const categoryProducts = filterProductsByCategory(currentPage)
    renderProductGrid(categoryProducts, "products-grid")
  } else if (currentPage === "instakhaadi") {
    const instaProducts = filterProductsByCategory("instakhaadi")
    renderProductGrid(instaProducts, "instakhaadi-grid")
  }

  // Render product detail
  if (currentPage === "product-detail") {
    const productId = Number.parseInt(getQueryParam("id"))
    const product = products.find((p) => p.id === productId)

    if (product) {
      document.getElementById("product-image").src = product.image
      document.getElementById("product-image").alt = product.name
      document.getElementById("product-name").textContent = product.name
      document.getElementById("product-price").textContent = formatPrice(product.price)
      document.getElementById("product-description").textContent = product.description

      const addToCartBtn = document.getElementById("add-to-cart-btn")
      if (addToCartBtn) {
        addToCartBtn.addEventListener("click", () =>
          addToCart(product.id, { preventDefault() {}, target: addToCartBtn, stopPropagation() {} }),
        )
      }

      const sizeButtons = document.querySelectorAll(".product-detail__size-btn")
      sizeButtons.forEach((btn) => {
        btn.addEventListener("click", () => {
          sizeButtons.forEach((b) => b.classList.remove("active"))
          btn.classList.add("active")
        })
      })
    }
  }

  // Render cart
  if (currentPage === "cart") {
    renderCart()
  }
})
