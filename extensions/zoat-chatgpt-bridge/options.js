const form = document.getElementById("add");
const status = document.getElementById("status");
const list = document.getElementById("blogs");

function pattern(origin) {
  const url = new URL(origin);
  return url.protocol + "//" + url.hostname + "/*";
}
async function syncScripts(origins) {
  const old = await chrome.scripting.getRegisteredContentScripts();
  const ids = old.filter((s) => s.id.startsWith("zoat-blog-")).map((s) => s.id);
  if (ids.length) await chrome.scripting.unregisterContentScripts({ids});
  const patterns = [...new Set(origins.map(pattern))];
  if (patterns.length) await chrome.scripting.registerContentScripts(patterns.map((p, i) => ({
    id:"zoat-blog-" + i, matches:[p], js:["blog.js", "github.js"], css:["github.css"], runAt:"document_idle"
  })));
}
async function save(origins) {
  await syncScripts(origins);
  await chrome.storage.local.set({origins});
  await render();
}
async function render() {
  const {origins = []} = await chrome.storage.local.get("origins");
  list.replaceChildren();
  origins.forEach((origin) => {
    const row = document.createElement("li");
    row.textContent = origin === "https://github.com" ? "https://github.com/enogrob/project-zoat (Markdown)" : origin;
    const remove = document.createElement("button");
    remove.textContent = "Remove";
    remove.addEventListener("click", async () => {
      try {
        const current = (await chrome.storage.local.get("origins")).origins || [];
        await save(current.filter((x) => x !== origin));
        const p = pattern(origin);
        if (!current.filter((x) => x !== origin).some((x) => pattern(x) === p)) {
          await chrome.permissions.remove({origins:[p]});
        }
        status.textContent = "Removed. Reload the blog tab.";
      } catch (error) { status.textContent = error.message; }
    });
    row.appendChild(remove);
    list.appendChild(row);
  });
}
async function authorizeWebsite(value) {
  const url = new URL(value);
  if (url.protocol !== "https:" && !(url.protocol === "http:" && ["localhost","127.0.0.1"].includes(url.hostname))) {
    throw new Error("Use HTTPS or a local HTTP address.");
  }
  const origin = url.origin;
  const granted = await chrome.permissions.request({origins:[pattern(origin)]});
  if (!granted) throw new Error("Permission was not granted.");
  const {origins = []} = await chrome.storage.local.get("origins");
  await save([...new Set([...origins, origin])]);
  status.textContent = "Authorized " + origin + ". Reload the website tab.";
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  try {
    await authorizeWebsite(document.getElementById("origin").value);
    form.reset();
  } catch (error) { status.textContent = error.message; }
});

document.querySelectorAll("[data-origin]").forEach((button) => {
  button.addEventListener("click", async () => {
    try { await authorizeWebsite(button.dataset.origin); }
    catch (error) { status.textContent = error.message; }
  });
});
render();
