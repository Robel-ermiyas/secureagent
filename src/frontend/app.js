/* SecureAgent Frontend Client Logic (SA-SRC-FE-004) */

const STORAGE_KEY = "secureagent_user";

function getCurrentUser() {
  const raw = sessionStorage.getItem(STORAGE_KEY);
  return raw ? JSON.parse(raw) : null;
}

function initLoginPage() {
  const form = document.getElementById("login-form");
  if (!form) return;

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const userId = document.getElementById("user-id").value.trim();
    const password = document.getElementById("password").value;
    const errorBox = document.getElementById("login-error");
    errorBox.hidden = true;

    const res = await fetch("/api/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ user_id: userId, password }),
    });
    const data = await res.json();
    if (!res.ok) {
      errorBox.textContent = data.error || "Sign in failed.";
      errorBox.hidden = false;
      return;
    }
    sessionStorage.setItem(STORAGE_KEY, JSON.stringify(data.user));
    window.location.href = "/index.html";
  });
}

async function initDashboardPage() {
  const servicesList = document.getElementById("services-list");
  if (!servicesList) return;

  const user = getCurrentUser();
  if (!user) {
    window.location.href = "/login.html";
    return;
  }

  document.getElementById("user-badge").textContent = `${user.name} (${user.role})`;
  document.getElementById("logout-btn").addEventListener("click", () => {
    sessionStorage.removeItem(STORAGE_KEY);
    window.location.href = "/login.html";
  });

  const svcRes = await fetch("/api/services");
  const svcData = await svcRes.json();
  const select = document.getElementById("service-select");

  svcData.services.forEach((svc) => {
    const card = document.createElement("div");
    card.className = "service-card";
    card.innerHTML = `<h4>${svc.name}</h4><p>${svc.description}</p><small>Allowed roles: ${svc.allowed_roles.join(", ")}</small>`;
    servicesList.appendChild(card);

    const opt = document.createElement("option");
    opt.value = svc.id;
    opt.textContent = `${svc.id} — ${svc.name}`;
    select.appendChild(opt);
  });

  async function refreshRequests() {
    const reqRes = await fetch("/api/requests");
    const reqData = await reqRes.json();
    const ul = document.getElementById("requests-list");
    ul.innerHTML = "";
    reqData.requests.forEach((r) => {
      const li = document.createElement("li");
      li.textContent = `${r.request_id}: ${r.service_name} (${r.status}) — ${r.user_id}`;
      ul.appendChild(li);
    });
  }

  await refreshRequests();

  document.getElementById("request-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const feedback = document.getElementById("request-feedback");
    feedback.hidden = true;
    feedback.className = "feedback-msg";

    const res = await fetch("/api/requests", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        user_id: user.id,
        role: user.role,
        service_id: select.value,
        notes: document.getElementById("request-notes").value,
      }),
    });
    const data = await res.json();
    if (!res.ok) {
      feedback.textContent = data.error || "Request rejected.";
      feedback.hidden = false;
      return;
    }
    feedback.textContent = `Submitted ${data.request_id} (${data.status}).`;
    feedback.className = "feedback-msg ok";
    feedback.hidden = false;
    document.getElementById("request-notes").value = "";
    await refreshRequests();
  });
}

document.addEventListener("DOMContentLoaded", () => {
  initLoginPage();
  initDashboardPage();
});
