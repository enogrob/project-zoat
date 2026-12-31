// Add actions to rendered Markdown in the public project-zoat repository.
(() => {
  if (location.hostname !== "github.com") return;

  function isProjectPage() {
    const path = location.pathname.toLowerCase();
    return path === "/enogrob/project-zoat" || path === "/enogrob/project-zoat/" ||
      /^\/enogrob\/project-zoat\/blob\/.+\.md$/.test(path);
  }

  const copyIcon = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="8" y="8" width="13" height="13" rx="2"/><path d="M16 8V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h3"/></svg>';
  const checkIcon = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="m5 12 4 4L19 6"/></svg>';
  // OpenAI mark: https://github.com/openai/harmony/blob/main/demo/harmony-demo/public/openai_logo.svg
  const chatIcon = '<svg viewBox="22.8965 23.1317 81.2495 80.5243" width="18" height="18" aria-hidden="true"><path d="M54.0593 52.4423V44.7925C54.0593 44.1482 54.3011 43.6649 54.8645 43.3432L70.2451 34.4855C72.3387 33.2777 74.835 32.7143 77.4114 32.7143C87.0741 32.7143 93.1945 40.2032 93.1945 48.1748C93.1945 48.7383 93.1945 49.3826 93.1137 50.0269L77.1698 40.6859C76.2036 40.1225 75.237 40.1225 74.2708 40.6859L54.0593 52.4423ZM89.9731 82.2365V63.9572C89.9731 62.8296 89.4896 62.0243 88.5236 61.4608L68.3121 49.7043L74.9151 45.9194C75.4786 45.5977 75.9619 45.5977 76.5255 45.9194L91.9059 54.7771C96.3351 57.3542 99.3141 62.8296 99.3141 68.1438C99.3141 74.2635 95.6908 79.9005 89.9731 82.2359V82.2365ZM49.3084 66.1318L42.7054 62.2668C42.142 61.9451 41.9002 61.4616 41.9002 60.8174V43.1022C41.9002 34.4864 48.5032 27.9634 57.4416 27.9634C60.824 27.9634 63.9638 29.091 66.6218 31.1041L50.7585 40.2841C49.7926 40.8475 49.3092 41.6527 49.3092 42.7805V66.1325L49.3084 66.1318ZM63.5211 74.345L54.0593 69.0306V57.7576L63.5211 52.4432L72.9823 57.7576V69.0306L63.5211 74.345ZM69.6006 98.8248C66.2183 98.8248 63.0786 97.6972 60.4206 95.6843L76.2837 86.5041C77.2498 85.9407 77.7331 85.1355 77.7331 84.0077V60.6557L84.417 64.5207C84.9804 64.8424 85.2222 65.3257 85.2222 65.9702V83.6854C85.2222 92.3012 78.5384 98.8241 69.6006 98.8241V98.8248ZM50.5162 80.8679L35.1356 72.0104C30.7064 69.4332 27.7274 63.958 27.7274 58.6436C27.7274 52.4432 31.4316 46.8871 37.1485 44.5517V62.9111C37.1485 64.0387 37.632 64.8439 38.598 65.4075L58.7294 77.0831L52.1265 80.8679C51.5631 81.1897 51.0796 81.1897 50.5162 80.8679ZM49.6309 94.0739C40.5316 94.0739 33.8479 87.2293 33.8479 78.7742C33.8479 78.1299 33.9286 77.4857 34.0087 76.8414L49.8719 86.0214C50.8379 86.585 51.8047 86.585 52.7707 86.0214L72.9823 74.3459V81.9957C72.9823 82.64 72.7406 83.1233 72.177 83.445L56.7966 92.3027C54.7029 93.5105 52.2065 94.0739 49.6301 94.0739H49.6309ZM69.6006 103.656C79.3442 103.656 87.4767 96.731 89.3295 87.551C98.3481 85.2156 104.146 76.7605 104.146 68.1447C104.146 62.5077 101.73 57.0325 97.382 53.0866C97.7846 51.3955 98.0262 49.7043 98.0262 48.014C98.0262 36.4992 88.6852 27.8825 77.8948 27.8825C75.7211 27.8825 73.6274 28.2043 71.5336 28.9294C67.9095 25.3862 62.9169 23.1317 57.4416 23.1317C47.6981 23.1317 39.5656 30.0563 37.7129 39.2364C28.6942 41.5718 22.8965 50.0269 22.8965 58.6427C22.8965 64.2797 25.312 69.7549 29.6604 73.7008C29.2578 75.3919 29.0161 77.0831 29.0161 78.7735C29.0161 90.2883 38.3571 98.9048 49.1474 98.9048C51.3212 98.9048 53.415 98.5831 55.5088 97.858C59.132 101.401 64.1246 103.656 69.6006 103.656Z" fill="currentColor"/></svg>';

  function action(label, icon) {
    const button = document.createElement("button");
    button.type = "button";
    button.title = label;
    button.setAttribute("aria-label", label);
    button.innerHTML = icon;
    return button;
  }

  async function scan() {
    const {origins = []} = await chrome.storage.local.get("origins");
    if (!origins.includes(location.origin) || !isProjectPage()) {
      document.querySelectorAll(".zoat-github-actions").forEach((node) => node.remove());
      return;
    }
    document.querySelectorAll(".markdown-body pre").forEach((pre) => {
      if (pre.previousElementSibling?.classList.contains("zoat-github-actions")) return;
      const code = pre.querySelector("code") || pre;
      if (!code.textContent.trim()) return;
      const actions = document.createElement("div");
      actions.className = "zoat-github-actions";

      const copy = action("Copy code", copyIcon);
      let timer;
      copy.addEventListener("click", async () => {
        try {
          await navigator.clipboard.writeText(code.textContent);
          copy.innerHTML = checkIcon;
          copy.title = "Copied!";
          copy.setAttribute("aria-label", "Code copied");
          clearTimeout(timer);
          timer = setTimeout(() => {
            copy.innerHTML = copyIcon;
            copy.title = "Copy code";
            copy.setAttribute("aria-label", "Copy code");
          }, 2000);
        } catch (_) { copy.title = "Copy failed"; }
      });

      const chat = action("Ask ChatGPT", chatIcon);
      chat.addEventListener("click", () => {
        chrome.runtime.sendMessage({type:"ZOAT_OPEN_CODE", text:code.textContent}, (response) => {
          const error = chrome.runtime.lastError;
          if (error || !response?.ok) {
            chat.title = response?.error || "Could not insert code into ChatGPT";
            chat.setAttribute("aria-label", chat.title);
            const notice = document.createElement("span");
            notice.setAttribute("role", "alert");
            notice.textContent = chat.title;
            actions.appendChild(notice);
            setTimeout(() => notice.remove(), 7000);
          }
        });
      });
      actions.append(copy, chat);
      pre.before(actions);
    });
  }

  let scheduled = false;
  function schedule() {
    if (scheduled) return;
    scheduled = true;
    setTimeout(() => { scheduled = false; scan().catch(console.error); }, 100);
  }
  schedule();
  new MutationObserver(schedule).observe(document.body, {childList:true, subtree:true});
  document.addEventListener("turbo:load", schedule);
  document.addEventListener("pjax:end", schedule);
})();
