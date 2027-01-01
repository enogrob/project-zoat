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
  const form = editor.closest("form");
  const buttons = [...(form || document).querySelectorAll("button")];
  const isSend = (button) => {
    const label = [button.getAttribute("aria-label"), button.title,
      button.getAttribute("data-testid"), button.id].join(" ");
    if (/stop|cancel|interrupt|parar|cancelar|interromper/i.test(label)) return false;
    return /send[-_ ]?(button|message|prompt)|composer-submit-button|enviar|enviar mensagem|send prompt/i.test(label);
  };
  return buttons.find(isSend) ||
    (form && [...form.querySelectorAll('button[type="submit"]')].find((button) =>
      !/stop|cancel|interrupt|parar|cancelar|interromper/i.test(
        [button.getAttribute("aria-label"), button.title, button.getAttribute("data-testid")].join(" ")
      ))) || null;
}

function currentEditor() {
  return document.querySelector("#prompt-textarea") ||
    document.querySelector('form [contenteditable="true"][role="textbox"]');
}

async function waitForSubmission(original, text) {
  for (let i = 0; i < 30; i++) {
    await new Promise((resolve) => setTimeout(resolve, 100));
    const current = currentEditor();
    if (!current || !normalizeText(editorText(current))) return true;
    if (normalizeText(editorText(current)) !== normalizeText(text) &&
        normalizeText(current.textContent || "") !== normalizeText(text)) return false;
  }
  return false;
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
      if (await waitForSubmission(current, text)) return {ok:true, submitted:true};
      return {ok:false, error:"Send was clicked but ChatGPT did not clear the composer. Review it before retrying."};
    }
  }
  // Some layouts expose no identifiable Send button. Dispatch Return once.
  const current = currentEditor();
  if (current && [editorText(current), current.textContent || ""].map(normalizeText).includes(normalizeText(text))) {
    current.focus();
    for (const type of ["keydown", "keypress", "keyup"]) {
      current.dispatchEvent(new KeyboardEvent(type, {key:"Enter", code:"Enter", keyCode:13, which:13,
        bubbles:true, cancelable:true}));
    }
    if (await waitForSubmission(current, text)) return {ok:true, submitted:true};
  }
  showBridgeNotice("Code is ready. Press Return to send it.");
  return {ok:false, error:"ChatGPT did not submit the code. Press Return in the composer."};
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
