const API_URL = "/users";

document.addEventListener("DOMContentLoaded", () => {
  const userTableBody = document.querySelector("#userTable tbody");
  const userForm = document.querySelector("#userForm");

  // Load all users
  async function loadUsers() {
    const res = await fetch(API_URL);
    const users = await res.json();
    userTableBody.innerHTML = "";
    users.forEach(user => {
      const row = document.createElement("tr");
      row.innerHTML = `
        <td>${user.id}</td>
        <td>${user.name}</td>
        <td>${user.email}</td>
        <td class="text-end">
          <button class="btn btn-sm btn-danger" onclick="deleteUser(${user.id})">Delete</button>
        </td>
      `;
      userTableBody.appendChild(row);
    });
  }

  // Add new user
  userForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const name = document.querySelector("#name").value;
    const email = document.querySelector("#email").value;
    await fetch(API_URL, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ name, email })
    });
    userForm.reset();
    loadUsers();
  });

  // Delete user
  window.deleteUser = async (id) => {
    await fetch(`${API_URL}/${id}`, { method: "DELETE" });
    loadUsers();
  };

  loadUsers();
});
