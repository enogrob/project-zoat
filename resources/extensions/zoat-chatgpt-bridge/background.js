const CHAT_URL = "https://chatgpt.com/";

async function insertCode(text, sourceTab) {
  const tabs = await chrome.tabs.query({url: "https://chatgpt.com/*"});
  // Prefer the ChatGPT tab paired with the source in Chrome Split View.
  const paired = sourceTab && Number.isInteger(sourceTab.splitViewId) && sourceTab.splitViewId >= 0
    ? tabs.find((tab) => tab.windowId === sourceTab.windowId && tab.splitViewId === sourceTab.splitViewId)
    : null;
  // Otherwise prefer a conversation, then the most recently accessed tab.
  tabs.sort((a, b) => {
    const conversation = (tab) => /\/c\//.test(new URL(tab.url).pathname) ? 1 : 0;
    return conversation(b) - conversation(a) || (b.lastAccessed || 0) - (a.lastAccessed || 0);
  });
  const tab = paired || tabs[0] || await chrome.tabs.create({url: CHAT_URL, active: true});
  await chrome.windows.update(tab.windowId, {focused: true});
  await chrome.tabs.update(tab.id, {active: true});

  // A newly opened or loading tab may not have its content script yet.
  for (let attempt = 0; attempt < 30; attempt++) {
    try {
      const result = await chrome.tabs.sendMessage(tab.id, {type: "ZOAT_INSERT_CODE", text});
      if (result?.ok) return;
      if (result?.error) throw new Error(result.error);
    } catch (error) {
      if (error.message === "Composer unavailable") {
        // Allow time for the page to finish loading.
      } else if (!/receiving end|connection|message port/i.test(error.message)) {
        throw error;
      }
    }
    await new Promise((resolve) => setTimeout(resolve, 500));
  }
  throw new Error("Open or sign in to ChatGPT, then try again.");
}

chrome.runtime.onMessage.addListener((message, sender, respond) => {
  if (message?.type !== "ZOAT_OPEN_CODE" || !sender.url ||
      typeof message.text !== "string" || !message.text.trim() || message.text.length > 100000) return;
  (async () => {
    const {origins = []} = await chrome.storage.local.get("origins");
    const source = new URL(sender.url);
    if (!origins.includes(source.origin)) throw new Error("This site is not authorized.");
    if (source.hostname === "github.com" &&
        !/^\/enogrob\/project-zoat(?:\/?$|\/blob\/.+\.md$)/i.test(source.pathname)) {
      throw new Error("GitHub support is limited to project-zoat Markdown.");
    }
    await insertCode(message.text, sender.tab);
  })().then(() => respond({ok:true}), (error) => respond({ok:false, error:error.message}));
  return true;
});

chrome.action.onClicked.addListener(() => chrome.runtime.openOptionsPage());

chrome.runtime.onInstalled.addListener(async () => {
  const {origins = []} = await chrome.storage.local.get("origins");
  const registered = await chrome.scripting.getRegisteredContentScripts();
  const ids = registered.filter((s) => s.id.startsWith("zoat-blog-")).map((s) => s.id);
  if (ids.length) await chrome.scripting.unregisterContentScripts({ids});
  const patterns = [...new Set(origins.map((origin) => {
    const url = new URL(origin);
    return url.protocol + "//" + url.hostname + "/*";
  }))];
  if (patterns.length) await chrome.scripting.registerContentScripts(patterns.map((p, i) => ({
    id:"zoat-blog-" + i, matches:[p], js:["blog.js", "github.js"], css:["github.css"], runAt:"document_idle"
  })));
});
