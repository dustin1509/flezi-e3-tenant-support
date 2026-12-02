// Minimal chat client: POST /api/chat and read the SSE stream frame by frame.
const sessionId = (() => {
  try {
    const saved = sessionStorage.getItem("session_id");
    if (saved) return saved;
    const id = crypto.randomUUID().slice(0, 12);
    sessionStorage.setItem("session_id", id);
    return id;
  } catch {
    return crypto.randomUUID().slice(0, 12);
  }
})();

const $ = (id) => document.getElementById(id);

function addMessage(text, role, meta) {
  const el = document.createElement("div");
  el.className = `msg ${role}`;
  el.textContent = text;
  if (meta) {
    const m = document.createElement("div");
    m.className = "meta";
    m.textContent = meta;
    el.appendChild(m);
  }
  $("messages").appendChild(el);
  $("messages").scrollTop = $("messages").scrollHeight;
}

function describe(answer) {
  const parts = [];
  if (answer.citations?.length) {
    parts.push("Sources: " + answer.citations.map((c) => `${c.file} §${c.section}`).join(", "));
  }
  if (answer.ticket) {
    parts.push(`Ticket ${answer.ticket.id} · ${answer.ticket.urgency} · due ${answer.ticket.sla_due}`);
  }
  if (answer.status !== "ok") parts.push(`status: ${answer.status}`);
  return parts.join("\n");
}

function handle(frame) {
  if (frame.kind === "start") $("steps").innerHTML = "";
  if (frame.kind === "step") {
    const li = document.createElement("li");
    li.textContent = frame.node;
    $("steps").appendChild(li);
  }
  if (frame.kind === "answer") addMessage(frame.answer.text, "bot", describe(frame.answer));
  if (frame.kind === "error") addMessage(frame.error, "bot error");
}

async function send(message) {
  addMessage(message, "user");
  const res = await fetch("/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ session_id: sessionId, message }),
  });
  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";
  while (true) {
    const { value, done } = await reader.read();
    if (done) break;
    buffer += decoder.decode(value, { stream: true });
    const frames = buffer.split("\n\n");
    buffer = frames.pop();
    for (const raw of frames) {
      if (raw.startsWith("data: ")) handle(JSON.parse(raw.slice(6)));
    }
  }
}

$("form").addEventListener("submit", (e) => {
  e.preventDefault();
  const text = $("input").value.trim();
  if (!text) return;
  $("input").value = "";
  send(text);
});

$("reset").addEventListener("click", async () => {
  await fetch("/api/chat/reset", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ session_id: sessionId }),
  });
  $("messages").innerHTML = "";
  $("steps").innerHTML = "";
});

fetch("/api/demo-questions")
  .then((r) => r.json())
  .then((questions) => {
    for (const q of questions) {
      const b = document.createElement("button");
      b.type = "button";
      b.textContent = q;
      b.addEventListener("click", () => send(q));
      $("chips").appendChild(b);
    }
  });
