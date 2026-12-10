
const API_BASE_URL = "http://127.0.0.1:8000";

const content = document.getElementById("content");
const pageTitle = document.getElementById("page-title");
const connectionStatus = document.getElementById("connection-status");

let currentPage = "dashboard";
let currentBooksFilters = {};

// -----------------------------
// API SERVICE
// -----------------------------

async function apiRequest(endpoint, options = {}) {
    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
        ...options,
        headers: {
            "Content-Type": "application/json",
            ...options.headers
        }
    });

    if (!response.ok) {
        const error = await response.json().catch(() => ({}));
        throw new Error(
            error.detail || `Request failed: ${response.status}`
        );
    }

    if (response.status === 204) return null;

    return response.json();
}

function showToast(message) {
    const toast = document.getElementById("toast");

    toast.textContent = message;
    toast.classList.add("show");

    setTimeout(() => {
        toast.classList.remove("show");
    }, 3000);
}

function escapeHTML(value) {
    return String(value ?? "").replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[char]);
}

function handleError(error) {
    console.error(error);
    showToast(error.message || "Something went wrong.");
}

function getBadge(value) {
    const safe = escapeHTML(value || "Unknown");
    const cssClass = safe.toLowerCase();

    return `<span class="badge badge-${cssClass}">${safe}</span>`;
}

// -----------------------------
// NAVIGATION
// -----------------------------

document.querySelectorAll("[data-page]").forEach(button => {
    button.addEventListener("click", () => {
        document.querySelectorAll("[data-page]").forEach(item => {
            item.classList.remove("active");
        });

        button.classList.add("active");
        loadPage(button.dataset.page);
    });
});

async function loadPage(page) {
    currentPage = page;

    pageTitle.textContent =
        page.charAt(0).toUpperCase() + page.slice(1);

    try {
        switch (page) {
            case "dashboard":
                await renderDashboard();
                break;

            case "books":
                await renderBooks();
                break;

            case "members":
                await renderResource("members");
                break;

            case "publishers":
                await renderResource("publishers");
                break;

            case "loans":
                await renderResource("loans");
                break;

            case "reservations":
                await renderResource("reservations");
                break;
        }
    } catch (error) {
        handleError(error);
        content.innerHTML = `
            <div class="panel">
                <h2>Unable to load this section</h2>
                <p>${escapeHTML(error.message)}</p>
                <button class="btn btn-primary" onclick="loadPage('${page}')">
                    Try again
                </button>
            </div>
        `;
    }
}

// -----------------------------
// DASHBOARD
// -----------------------------

async function renderDashboard() {
    const stats = await apiRequest("/dashboard/stats");

    const cards = [
        ["📚", "Total Books", stats.total_books],
        ["👥", "Total Members", stats.total_members],
        ["🏢", "Publishers", stats.total_publishers],
        ["📋", "Active Loans", stats.active_loans],
        ["⚠️", "Overdue Loans", stats.overdue_loans],
        ["🔖", "Pending Reservations", stats.pending_reservations]
    ];

    content.innerHTML = `
        <div class="stats-grid">
            ${cards.map(card => `
                <div class="stat-card">
                    <div class="stat-icon">${card[0]}</div>
                    <p class="stat-title">${card[1]}</p>
                    <h2>${card[2]}</h2>
                </div>
            `).join("")}
        </div>

        <div class="panel">
            <div class="panel-header">
                <h2>Welcome to your library dashboard</h2>
            </div>
            <p>
                Manage books, members, publishers, loans and reservations
                from one place.
            </p>
        </div>
    `;
}

// -----------------------------
// RESOURCE CONFIGURATION
// -----------------------------

const resourceConfig = {
    members: {
        endpoint: "/members/",
        id: "Member_ID",
        title: "Members",
        fields: [
            { name: "Member_ID", label: "Member ID", type: "number", create: true },
            { name: "Full_Name", label: "Full Name", required: true },
            {
                name: "Member_Type",
                label: "Member Type",
                type: "select",
                options: ["Student", "Faculty", "Staff"]
            },
            { name: "Email", label: "Email", type: "email", required: true },
            {
                name: "Status",
                label: "Status",
                type: "select",
                options: ["Active", "Suspended"]
            }
        ],
        columns: [
            "Member_ID", "Full_Name", "Member_Type", "Email", "Status"
        ]
    },

    publishers: {
        endpoint: "/publishers/",
        id: "Publisher_ID",
        title: "Publishers",
        fields: [
            { name: "Publisher_ID", label: "Publisher ID", type: "number", create: true },
            { name: "Publisher_Name", label: "Publisher Name", required: true },
            { name: "Country", label: "Country" },
            { name: "Contact_Email", label: "Contact Email", type: "email" }
        ],
        columns: [
            "Publisher_ID", "Publisher_Name", "Country", "Contact_Email"
        ]
    },

    loans: {
        endpoint: "/loans/",
        id: "Loan_ID",
        title: "Loans",
        fields: [
            { name: "Loan_ID", label: "Loan ID", type: "number", create: true },
            { name: "Book_ID", label: "Book ID", type: "number", required: true },
            { name: "Member_ID", label: "Member ID", type: "number", required: true },
            { name: "Issue_Date", label: "Issue Date", type: "date", required: true },
            { name: "Due_Date", label: "Due Date", type: "date", required: true },
            { name: "Return_Date", label: "Return Date", type: "date" }
        ],
        columns: [
            "Loan_ID", "Book_ID", "Member_ID",
            "Issue_Date", "Due_Date", "Return_Date"
        ]
    },

    reservations: {
        endpoint: "/reservations/",
        id: "Reservation_ID",
        title: "Reservations",
        fields: [
            {
                name: "Reservation_ID",
                label: "Reservation ID",
                type: "number",
                create: true
            },
            { name: "Book_ID", label: "Book ID", type: "number", required: true },
            { name: "Member_ID", label: "Member ID", type: "number", required: true },
            {
                name: "Reservation_Date",
                label: "Reservation Date",
                type: "date",
                required: true
            },
            {
                name: "Status",
                label: "Status",
                type: "select",
                options: ["Pending", "Fulfilled", "Cancelled"]
            }
        ],
        columns: [
            "Reservation_ID", "Book_ID", "Member_ID",
            "Reservation_Date", "Status"
        ]
    }
};

// -----------------------------
// GENERIC RESOURCE MANAGEMENT
// -----------------------------

async function renderResource(resource) {
    const config = resourceConfig[resource];

    let records;

    if (resource === "loans") {
        records = await apiRequest(config.endpoint);
    } else {
        records = await apiRequest(config.endpoint);
    }

    if (!Array.isArray(records)) {
        throw new Error("The API did not return a list.");
    }

    let extraActions = "";

    if (resource === "loans") {
        extraActions = `
            <button class="btn btn-small btn-secondary"
                data-action="overdue">
                Overdue loans
            </button>
        `;
    }

    content.innerHTML = `
        <div class="panel">
            <div class="panel-header">
                <h2>${config.title} Management</h2>
                <div>
                    ${extraActions}
                    <button class="btn btn-primary"
                        data-action="add"
                        data-resource="${resource}">
                        + Add ${resource.slice(0, -1)}
                    </button>
                </div>
            </div>

            <div class="table-wrapper">
                <table>
                    <thead>
                        <tr>
                            ${config.columns.map(column =>
                                `<th>${column.replaceAll("_", " ")}</th>`
                            ).join("")}
                            <th>Actions</th>
                        </tr>
                    </thead>

                    <tbody>
                        ${records.map(record => `
                            <tr>
                                ${config.columns.map(column => `
                                    <td>
                                        ${column === "Status"
                                            ? getBadge(record[column])
                                            : escapeHTML(record[column] ?? "-")}
                                    </td>
                                `).join("")}

                                <td>
                                    <button class="btn btn-small btn-secondary"
                                        data-action="edit"
                                        data-resource="${resource}"
                                        data-id="${record[config.id]}">
                                        Edit
                                    </button>

                                    ${resource === "loans" && !record.Return_Date
                                        ? `<button class="btn btn-small btn-success"
                                            data-action="return"
                                            data-id="${record.Loan_ID}">
                                            Return
                                           </button>`
                                        : ""}

                                    <button class="btn btn-small btn-danger"
                                        data-action="delete"
                                        data-resource="${resource}"
                                        data-id="${record[config.id]}">
                                        Delete
                                    </button>
                                </td>
                            </tr>
                        `).join("")}
                    </tbody>
                </table>
            </div>

            ${records.length === 0
                ? `<p class="empty-state">No records found.</p>`
                : ""}
        </div>

        <div id="resource-form"></div>
    `;
}

// -----------------------------
// BOOKS MANAGEMENT
// -----------------------------

async function renderBooks(filters = currentBooksFilters) {
    currentBooksFilters = filters;

    const params = new URLSearchParams();

    Object.entries(filters).forEach(([key, value]) => {
        if (value !== "" && value !== undefined && value !== null) {
            params.append(key, value);
        }
    });

    const query = params.toString();
    const books = await apiRequest(
        `/books/${query ? `?${query}` : ""}`
    );

    content.innerHTML = `
        <div class="panel">
            <div class="panel-header">
                <h2>Books Management</h2>
                <button class="btn btn-primary"
                    data-action="add"
                    data-resource="books">
                    + Add Book
                </button>
            </div>

            <form id="book-search" class="search-bar">
                <input name="title" placeholder="Search title"
                    value="${escapeHTML(filters.title || "")}">

                <input name="genre" placeholder="Genre"
                    value="${escapeHTML(filters.genre || "")}">

                <input name="isbn" placeholder="ISBN"
                    value="${escapeHTML(filters.isbn || "")}">

                <input name="publisher_id" type="number"
                    placeholder="Publisher ID"
                    value="${escapeHTML(filters.publisher_id || "")}">

                <button class="btn btn-primary" type="submit">
                    Search
                </button>

                <button class="btn btn-secondary"
                    type="button" data-action="clear-search">
                    Clear
                </button>
            </form>

            <div class="table-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th>Book ID</th>
                            <th>Title</th>
                            <th>ISBN</th>
                            <th>Genre</th>
                            <th>Year</th>
                            <th>Publisher ID</th>
                            <th>Actions</th>
                        </tr>
                    </thead>

                    <tbody>
                        ${books.map(book => `
                            <tr>
                                <td>${escapeHTML(book.Book_ID)}</td>
                                <td>${escapeHTML(book.Title)}</td>
                                <td>${escapeHTML(book.ISBN)}</td>
                                <td>${escapeHTML(book.Genre || "-")}</td>
                                <td>${escapeHTML(book.Publication_Year || "-")}</td>
                                <td>${escapeHTML(book.Publisher_ID || "-")}</td>
                                <td>
                                    <button class="btn btn-small btn-secondary"
                                        data-action="edit"
                                        data-resource="books"
                                        data-id="${book.Book_ID}">
                                        Edit
                                    </button>

                                    <button class="btn btn-small btn-success"
                                        data-action="details"
                                        data-id="${book.Book_ID}">
                                        Details
                                    </button>

                                    <button class="btn btn-small btn-danger"
                                        data-action="delete"
                                        data-resource="books"
                                        data-id="${book.Book_ID}">
                                        Delete
                                    </button>
                                </td>
                            </tr>
                        `).join("")}
                    </tbody>
                </table>
            </div>

            ${books.length === 0
                ? `<p class="empty-state">No books found.</p>`
                : ""}
        </div>

        <div id="resource-form"></div>
    `;
}

// -----------------------------
// BOOK CONFIGURATION
// -----------------------------

resourceConfig.books = {
    endpoint: "/books/",
    id: "Book_ID",
    title: "Books",
    fields: [
        { name: "Book_ID", label: "Book ID", type: "number", create: true },
        { name: "Title", label: "Title", required: true },
        { name: "ISBN", label: "ISBN", required: true },
        { name: "Genre", label: "Genre" },
        { name: "Publication_Year", label: "Publication Year", type: "number" },
        { name: "Publisher_ID", label: "Publisher ID", type: "number" }
    ],
    columns: [
        "Book_ID", "Title", "ISBN", "Genre",
        "Publication_Year", "Publisher_ID"
    ]
};

// -----------------------------
// CREATE / EDIT FORM
// -----------------------------

function showForm(resource, record = null) {
    const config = resourceConfig[resource];
    const formContainer = document.getElementById("resource-form");

    if (!formContainer) return;

    const isEditing = record !== null;

    formContainer.innerHTML = `
        <div class="panel">
            <div class="panel-header">
                <h2>${isEditing ? "Edit" : "Add"} ${config.title}</h2>
            </div>

            <form id="record-form" class="form-grid">
                ${config.fields
                    .filter(field => !(isEditing && field.create))
                    .map(field => {
                        const value = record ? record[field.name] ?? "" : "";
                        const required = field.required ? "required" : "";
                        const type = field.type || "text";

                        if (type === "select") {
                            return `
                                <div class="form-group">
                                    <label>${field.label}</label>
                                    <select name="${field.name}" ${required}>
                                        ${field.options.map(option => `
                                            <option value="${option}"
                                                ${value === option ? "selected" : ""}>
                                                ${option}
                                            </option>
                                        `).join("")}
                                    </select>
                                </div>
                            `;
                        }

                        return `
                            <div class="form-group">
                                <label>${field.label}</label>
                                <input
                                    name="${field.name}"
                                    type="${type}"
                                    value="${escapeHTML(value)}"
                                    ${required}
                                >
                            </div>
                        `;
                    }).join("")}

                <div class="form-actions">
                    <button type="submit" class="btn btn-primary">
                        ${isEditing ? "Save Changes" : "Create"}
                    </button>

                    <button type="button"
                        class="btn btn-secondary"
                        data-action="cancel-form">
                        Cancel
                    </button>
                </div>
            </form>
        </div>
    `;

    formContainer.scrollIntoView({ behavior: "smooth" });
}

// -----------------------------
// FORM SUBMISSION
// -----------------------------

content.addEventListener("submit", async event => {
    if (event.target.id === "book-search") {
        event.preventDefault();

        const formData = new FormData(event.target);
        const filters = Object.fromEntries(formData.entries());

        currentBooksFilters = filters;
        await renderBooks(filters);
        return;
    }

    if (event.target.id !== "record-form") return;

    event.preventDefault();

    const form = event.target;
    const formContainer = document.getElementById("resource-form");
    const resource = formContainer.dataset.resource;
    const recordId = formContainer.dataset.recordId;

    const config = resourceConfig[resource];
    const formData = new FormData(form);
    const data = {};

    config.fields
        .filter(field => !(recordId && field.create))
        .forEach(field => {
            const value = formData.get(field.name);

            if (field.type === "number") {
                data[field.name] = value === "" ? null : Number(value);
            } else {
                data[field.name] = value === "" ? null : value;
            }
        });

    try {
        if (recordId) {
            await apiRequest(
                `${config.endpoint}${recordId}`,
                {
                    method: "PUT",
                    body: JSON.stringify(data)
                }
            );

            showToast("Record updated successfully.");
        } else {
            await apiRequest(config.endpoint, {
                method: "POST",
                body: JSON.stringify(data)
            });

            showToast("Record created successfully.");
        }

        loadPage(resource);

    } catch (error) {
        handleError(error);
    }
});

// -----------------------------
// CLICK ACTIONS
// -----------------------------

content.addEventListener("click", async event => {
    const button = event.target.closest("[data-action]");

    if (!button) return;

    const action = button.dataset.action;
    const resource = button.dataset.resource;
    const id = button.dataset.id;

    try {
        if (action === "add") {
            showForm(resource);
            const formContainer = document.getElementById("resource-form");
            formContainer.dataset.resource = resource;
            formContainer.dataset.recordId = "";
        }

        if (action === "edit") {
            const config = resourceConfig[resource];
            const record = await apiRequest(`${config.endpoint}${id}`);

            showForm(resource, record);

            const formContainer = document.getElementById("resource-form");
            formContainer.dataset.resource = resource;
            formContainer.dataset.recordId = id;
        }

        if (action === "delete") {
            if (!confirm("Are you sure you want to delete this record?")) {
                return;
            }

            const config = resourceConfig[resource];

            await apiRequest(`${config.endpoint}${id}`, {
                method: "DELETE"
            });

            showToast("Record deleted successfully.");
            await loadPage(resource);
        }

        if (action === "cancel-form") {
            document.getElementById("resource-form").innerHTML = "";
        }

        if (action === "clear-search") {
            currentBooksFilters = {};
            await renderBooks({});
        }

        if (action === "details") {
            const book = await apiRequest(`/books/${id}/details`);

            alert(
                `Book: ${book.Title}\n` +
                `ISBN: ${book.ISBN}\n` +
                `Genre: ${book.Genre || "-"}\n` +
                `Year: ${book.Publication_Year || "-"}\n` +
                `Publisher: ${book.Publisher_Name || "-"}`
            );
        }

        if (action === "return") {
            if (!confirm("Confirm that this book has been returned?")) {
                return;
            }

            const today = new Date().toLocaleDateString("en-CA");

            await apiRequest(`/loans/${id}`, {
                method: "PUT",
                body: JSON.stringify({
                    Return_Date: today
                })
            });

            showToast("Book returned successfully.");
            await loadPage("loans");
        }

        if (action === "overdue") {
            const overdue = await apiRequest("/loans/overdue");

            alert(
                overdue.length
                    ? overdue.map(loan =>
                        `Loan ID: ${loan.Loan_ID} | Book ID: ${loan.Book_ID} | Due: ${loan.Due_Date}`
                    ).join("\n")
                    : "There are no overdue loans."
            );
        }

    } catch (error) {
        handleError(error);
    }
});

// -----------------------------
// CHECK BOOK AVAILABILITY
// -----------------------------

async function checkBookAvailability(bookId) {
    const result = await apiRequest(
        `/loans/availability/${bookId}`
    );

    return result;
}

// -----------------------------
// INITIALIZE APPLICATION
// -----------------------------

async function initializeApp() {
    try {
        await apiRequest("/");

        connectionStatus.textContent = "Connected";
        connectionStatus.style.color = "#4ade80";

    } catch (error) {
        connectionStatus.textContent = "Disconnected";
        connectionStatus.style.color = "#f87171";
        console.error("Backend connection failed:", error);
    }

    await loadPage("dashboard");
}

initializeApp();
