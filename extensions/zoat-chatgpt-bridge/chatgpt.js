// Insert and send code on a deliberate Bridge click. Preserve existing drafts.
function showBridgeNotice(message) {
  const notice = document.createElement("div");
  notice.setAttribute("role", "status");
  notice.textContent = message;
  Object.assign(notice.style, {position:"fixed",top:"16px",right:"16px",zIndex:"99999",
    background:"#222",color:"#fff",padding:"10px 14px",borderRadius:"6px"});
  document.body.appendChild(notice);
  setTimeout(() => notice.remove(), 7000);
}

function editorText(editor) {
  return editor instanceof HTMLTextAreaElement ? editor.value : (editor.innerText || editor.textContent || "");
}

function normalizeText(value) {
  return value.replace(/\s+/g, " ").trim();
}

async function insertAndSend(text) {
  const editor = document.querySelector("#prompt-textarea") ||
    document.querySelector('form [contenteditable="true"][role="textbox"]');
  if (!editor) return {ok:false, error:"Composer unavailable"};

  const hadDraft = Boolean(editorText(editor).trim());
  editor.focus();
  if (editor instanceof HTMLTextAreaElement) {
    const value = editor.value;
    const setter = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, "value").set;
    setter.call(editor, value + (value ? "\n\n" : "") + text);
    editor.dispatchEvent(new Event("input", {bubbles:true}));
    editor.setSelectionRange(editor.value.length, editor.value.length);
  } else {
    if (!editor.isContentEditable) return {ok:false, error:"Composer unavailable"};
    const selection = window.getSelection();
    const range = document.createRange();
    range.selectNodeContents(editor);
    range.collapse(false);
    selection.removeAllRanges();
    selection.addRange(range);
    if (!document.execCommand("insertText", false, (hadDraft ? "\n\n" : "") + text)) {
      return {ok:false, error:"ChatGPT could not insert the code. Copy and paste it manually."};
    }
  }

  // Never submit a draft that was already present or edited during insertion.
  if (hadDraft) {
    showBridgeNotice("Code added to your existing draft. Review it before sending.");
    return {ok:true, submitted:false};
  }
  for (let attempt = 0; attempt < 50; attempt++) {
    if (normalizeText(editorText(editor)) !== normalizeText(text)) {
      showBridgeNotice("The draft changed. Review it before sending.");
      return {ok:true, submitted:false};
    }
    const send = document.querySelector('button[data-testid="send-button"]') ||
      document.querySelector('button[aria-label="Send prompt"], button[aria-label="Send message"]');
    if (send && !send.disabled && send.getAttribute("aria-disabled") !== "true") {
      send.click();
      return {ok:true, submitted:true};
    }
    await new Promise((resolve) => setTimeout(resolve, 100));
  }
  showBridgeNotice("Code is ready. Press Return to send it.");
  return {ok:true, submitted:false};
}

let bridgeSending = false;
chrome.runtime.onMessage.addListener((message, sender, respond) => {
  if (sender.id !== chrome.runtime.id || message?.type !== "ZOAT_INSERT_CODE" || typeof message.text !== "string") return;
  if (bridgeSending) {
    respond({ok:false, error:"The bridge is already inserting code."});
    return;
  }
  bridgeSending = true;
  insertAndSend(message.text)
    .then(respond, () => respond({ok:false, error:"ChatGPT could not insert the code. Copy and paste it manually."}))
    .finally(() => { bridgeSending = false; });
  return true;
});
