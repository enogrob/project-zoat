// Runs only on origins enabled in the extension options.
(async () => {
  if (location.hostname === "github.com") return;
  const {origins = []} = await chrome.storage.local.get("origins");
  if (!origins.includes(location.origin) || globalThis.zoatBridgeInstalled) return;
  globalThis.zoatBridgeInstalled = true;

  document.addEventListener("click", (event) => {
    if (!event.isTrusted || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    const link = event.target instanceof Element && event.target.closest(".ask-chatgpt-button, .zoat-bridge-button");
    const code = link && link.closest("pre")?.querySelector("code");
    if (!code) return;
    event.preventDefault();
    event.stopImmediatePropagation();
    chrome.runtime.sendMessage({type:"ZOAT_OPEN_CODE", text:code.textContent}, (response) => {
      const error = chrome.runtime.lastError;
      if (error || !response?.ok) {
        const notice = document.createElement("div");
        notice.setAttribute("role","alert");
        notice.textContent = response?.error || "Could not insert code. Copy it and paste it into ChatGPT.";
        Object.assign(notice.style, {position:"fixed",bottom:"16px",right:"16px",zIndex:"99999",background:"#222",color:"#fff",padding:"12px",borderRadius:"6px"});
        document.body.appendChild(notice);
        setTimeout(() => notice.remove(), 7000);
      }
    });
  }, true);

  function addButtons() {
    document.querySelectorAll("pre").forEach((pre) => {
      if (!pre.querySelector("code") || pre.querySelector(".ask-chatgpt-button, .zoat-bridge-button")) return;
      const button = document.createElement("button");
      button.type = "button";
      button.className = "zoat-bridge-button";
      button.textContent = "Ask ChatGPT";
      button.title = "Insert code into ChatGPT";
      if (getComputedStyle(pre).position === "static") pre.style.position = "relative";
      Object.assign(button.style, {position:"absolute",top:"4px",right:"4px",cursor:"pointer",fontSize:"12px",padding:"4px 8px"});
      pre.appendChild(button);
    });
  }
  addButtons();
})();
