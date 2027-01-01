# ZOAT ChatGPT Bridge

An optional Chrome extension that places an Ask ChatGPT button beside code blocks on authorized websites. It also handles an existing `a.ask-chatgpt-button` inside a `pre` element. The extension prefers the ChatGPT tab paired with the source in Chrome split view, inserts and sends the selected code when the composer is empty. If a draft already exists, it appends the code and leaves the draft unsent for review. It opens a ChatGPT tab when none exists.

## Download

[Download ZOAT ChatGPT Bridge ZIP](https://github.com/enogrob/project-zoat/raw/refs/heads/main/resources/extensions/zoat-chatgpt-bridge-v1.2.8.zip) contains only the extension folder.

For source files, [browse the extension folder](https://github.com/enogrob/project-zoat/tree/main/resources/extensions/zoat-chatgpt-bridge).

## Install in Chrome

1. Extract the ZIP into a new location. Choose `zoat-chatgpt-bridge-v1.2.8/`, containing `manifest.json` and `options.html`. Avoid merging it with an older extracted folder.
2. Open [chrome://extensions](chrome://extensions) in Chrome and enable **Developer mode**. If the link is blocked, paste the address into the address bar.
3. Select **Load unpacked** and choose the extracted folder.
4. Open the extension's **Details → Extension options**.
5. Enter your blog URL and authorize its origin. Reload the blog and any open ChatGPT tabs.
6. Open [ChatGPT](https://chatgpt.com/) and sign in if needed. Click Ask ChatGPT beside a blog code block to insert and send it. Existing drafts are left unsent for review.

The [ZOAT blog](https://enogrob.github.io/) can be authorized in extension options. For local development, enter the full local origin, such as `http://127.0.0.1:4000`.

## GitHub documentation

To add the Ask ChatGPT icon beside GitHub's Copy control in rendered [project-zoat](https://github.com/enogrob/project-zoat) Markdown, open **Extension options** and choose **Authorize project-zoat on GitHub** under Suggested websites. The settings also offer **Authorize ZOAT blog**. Approve Chrome’s permission prompt for each site you choose, then reload the README or guide page. The bridge adds an OpenAI icon beside GitHub's native Copy button, matching its size and theme styling. GitHub actions are limited to this repository's README and Markdown files. It also supports code blocks without a nested `code` element.

Try the [interactive learning guide](https://github.com/enogrob/project-zoat/blob/main/docs/zoat-lang-iop-guide.md). After updating an unpacked installation, use **Reload** on `chrome://extensions` and reload the GitHub and ChatGPT tabs.

## Use alongside ChatGPT in Chrome split view

After installing the bridge and authorizing the sites

1. Open the [enogrob blog](https://enogrob.github.io/) in the first tab to keep up with the latest ZOAT posts. Choose a post with ZOAT code blocks and authorize the blog under **Extension options → Authorize ZOAT blog**. Reload the post after granting permission. For reference material, you can also open the [project-zoat](https://github.com/enogrob/project-zoat) README or Markdown guide and authorize it separately.
2. Open [ChatGPT](https://chatgpt.com/) in a second tab. Sign in if needed and reload both tabs.
3. Open [Chrome split view](https://support.google.com/chrome/answer/16971124). To keep its button in the toolbar, right-click the Split view icon beside the address bar and select **Pin**. Click the pinned icon and choose the other tab. You can also right-click a tab and choose **Add tab to new split view**.
4. Click the ChatGPT icon beside a code block to insert and send it. If a draft already exists, review and send the combined draft manually.

The bridge targets an open ChatGPT browser tab. Split view is a Chrome feature and may vary by version.

### Set up the split-view shortcuts

The screenshot shows an optional shortcut-based setup. Your shortcut names can differ.

1. Open Chrome **Split view** using the pinned toolbar button or the tab menu.
2. In the left pane, select your **ZOAT Lang IOP** shortcut, or open the [enogrob blog](https://enogrob.github.io/) to follow the latest posts.
3. In the right pane, select your **ChatGPT** shortcut or open [ChatGPT](https://chatgpt.com/). Sign in if needed.

![Chrome split view with numbered steps for the Split view button, the ZOAT Lang IOP shortcut and the ChatGPT shortcut](chatgpt-bridge-0.webp)

*The numbered shortcuts illustrate the setup. After opening a post, use the Bridge button beside a code block as shown below.*

### Send a code block to ChatGPT

![Annotated Chrome split view showing project-zoat on the left, a regular ChatGPT conversation on the right, and the Bridge and code-block buttons](chatgpt-bridge-split-view.webp)

*The numbered annotations show the Split view control, the project-zoat tab and the regular ChatGPT tab. The green annotations identify the Bridge and the code handoff. The screenshot illustrates the workflow; Chrome and ChatGPT controls may change.*

## Permissions and behavior

The extension requests ChatGPT access and asks for each website host when you authorize it. Only configured origins activate the blog integration. Remove an origin in the options page to stop integration there, then reload the blog. Clicking the ChatGPT icon submits code automatically when the composer is empty. Review code for sensitive information before clicking. If the composer already contains a draft, the bridge leaves it unsent. Modified clicks on an existing blog link retain its normal behavior.

When the source and ChatGPT share a Chrome split view, the paired ChatGPT tab is preferred. Otherwise, the bridge prefers the most recently accessed conversation. Chrome must expose the Split View tab identifier for pairing to be detected. The extension cannot target a ChatGPT desktop or Work side-panel conversation. ChatGPT may change its composer markup, requiring an update to `chatgpt.js`. If insertion fails, copy and paste the code manually.

## Files

- `manifest.json` declares the extension and permissions.
- `options.html` and `options.js` manage authorized blog origins.
- `blog.js` adds or handles code-block buttons.
- `background.js` selects and focuses a ChatGPT tab.
- `chatgpt.js` inserts text into the composer.

## Validation

Run `node --check background.js`, `node --check blog.js`, `node --check chatgpt.js` and `node --check options.js`. In Chrome, test automatic sending with an empty composer, preservation of an existing draft, multiple ChatGPT tabs, no ChatGPT tabs, and an unauthorized blog.
