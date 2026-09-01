const b64 = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));

async function deriveKey(password, salt, iterations) {
  const material = await crypto.subtle.importKey(
    "raw", new TextEncoder().encode(password), "PBKDF2", false, ["deriveKey"]);
  return crypto.subtle.deriveKey(
    { name: "PBKDF2", salt, iterations, hash: "SHA-256" },
    material, { name: "AES-GCM", length: 256 }, false, ["decrypt"]);
}

async function unlock(gate) {
  const form = gate.querySelector(".pk-gate__form");
  const salt = b64(gate.dataset.salt);
  const iv = b64(gate.dataset.iv);
  const iterations = Number(gate.dataset.iter);
  const ct = b64(gate.querySelector(".pk-gate__payload").textContent.trim());
  const key = await deriveKey(form.password.value, salt, iterations);
  const plain = await crypto.subtle.decrypt({ name: "AES-GCM", iv }, key, ct);
  const holder = document.createElement("div");
  holder.innerHTML = new TextDecoder().decode(plain);
  gate.replaceWith(...holder.childNodes);
}

document.addEventListener("submit", async (event) => {
  const form = event.target.closest(".pk-gate__form");
  if (!form) return;
  event.preventDefault();
  const gate = form.closest(".pk-gate");
  try {
    await unlock(gate);
  } catch {
    gate.querySelector(".pk-gate__error").hidden = false;
  }
});
