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
  // Rich-text editors may add paragraph breaks or change whitespace.
  return value.replace(/\s/g, "");
}

function findSendButton(editor) {
  const explicit = document.querySelector(
    'button[data-testid="send-button"], button#composer-submit-button, ' +
    'button[aria-label="Send prompt"], button[aria-label="Send message"]'
  );
  if (explicit && !/stop|cancel|interrupt/i.test(
    [explicit.getAttribute("aria-label"), explicit.getAttribute("data-testid"), explicit.title].join(" ")
  )) return explicit;
  const candidates = [...(editor.closest("form")?.querySelectorAll('button[type="submit"]') || [])]
    .filter((button) => !/stop|cancel|interrupt/i.test(
      [button.getAttribute("aria-label"), button.getAttribute("data-testid"), button.title].join(" ")
    ));
  return candidates.length === 1 ? candidates[0] : null;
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
  // Wait for ChatGPT to render its enabled Send button. The editor can be
  // replaced during a render, so locate it again on every attempt.
  for (let attempt = 0; attempt < 80; attempt++) {
    await new Promise((resolve) => setTimeout(resolve, 100));
    const current = document.querySelector("#prompt-textarea") ||
      document.querySelector('form [contenteditable="true"][role="textbox"]');
    if (!current) continue;
    const expected = normalizeText(text);
    const values = [editorText(current), current.textContent || ""].map(normalizeText);
    if (!values.includes(expected)) {
      if (values.some(Boolean)) {
        showBridgeNotice("The draft changed. Review it before sending.");
        return {ok:true, submitted:false};
      }
      continue;
    }
    const send = findSendButton(current);
    if (send && !send.disabled && send.getAttribute("aria-disabled") !== "true") {
      send.click();
      return {ok:true, submitted:true};
    }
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
