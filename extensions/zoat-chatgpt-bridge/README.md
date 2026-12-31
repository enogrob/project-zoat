# ZOAT ChatGPT Bridge

An optional Chrome extension that places an Ask ChatGPT button beside code blocks on authorized blogs. It also handles an existing `a.ask-chatgpt-button` inside a `pre` element. The extension focuses the most recently accessed ChatGPT conversation, inserts the code after any existing draft, and leaves sending to the reader. It opens a ChatGPT tab when none exists.

## Download

- [Download project-zoat ZIP](https://github.com/enogrob/project-zoat/archive/refs/heads/main.zip) downloads the entire repository.
- [Browse the extension folder](https://github.com/enogrob/project-zoat/tree/main/extensions/zoat-chatgpt-bridge) to inspect its files.
- Alternatively, open the [repository homepage](https://github.com/enogrob/project-zoat) and select **Code → Download ZIP**.

## Install in Chrome

1. Extract the ZIP and locate `project-zoat-main/extensions/zoat-chatgpt-bridge/`. This folder contains `manifest.json`.
2. Open [chrome://extensions](chrome://extensions) in Chrome and enable **Developer mode**.
3. Select **Load unpacked** and choose the folder containing `manifest.json`.
4. Open the extension's **Details → Extension options**.
5. Enter your blog URL and authorize its origin. Reload the blog and any open ChatGPT tabs.
6. Open [ChatGPT](https://chatgpt.com/) and sign in if needed. Click Ask ChatGPT beside a blog code block, then review the draft before sending.

## Example blog

The [ZOAT blog](https://enogrob.github.io/) can be authorized in extension options. For local development, enter the full local origin, such as `http://127.0.0.1:4000`.

## Permissions and behavior

The extension requests ChatGPT access and asks for each blog host when you authorize it. Only configured origins activate the blog integration. Remove an origin in the options page to stop integration there, then reload the blog. No code is submitted automatically. Modified clicks on an existing blog link retain its normal behavior.

When multiple ChatGPT conversations are open, the most recently accessed one is preferred. The extension cannot target a ChatGPT desktop or Work side-panel conversation. ChatGPT may change its composer markup, requiring an update to `chatgpt.js`. If insertion fails, copy and paste the code manually.

## Files

- `manifest.json` declares the extension and permissions.
- `options.html` and `options.js` manage authorized blog origins.
- `blog.js` adds or handles code-block buttons.
- `background.js` selects and focuses a ChatGPT tab.
- `chatgpt.js` inserts text into the composer.

## Validation

Run `node --check background.js`, `node --check blog.js`, `node --check chatgpt.js` and `node --check options.js`. In Chrome, test with an existing draft, multiple ChatGPT tabs, no ChatGPT tabs, and an unauthorized blog.
