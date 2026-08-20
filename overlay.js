(() => {
  const HOST_ID = "tab-history-root";
  const existing = document.getElementById(HOST_ID);
  if (existing) {
    existing.remove();
    window.__tabHistoryTeardown?.();
    return;
  }

  const host = document.createElement("div");
  host.id = HOST_ID;
  const shadow = host.attachShadow({ mode: "open" });
  document.documentElement.append(host);

  let items = [];
  let selectedIndex = -1;
  let currentIndex = -1;
  let port = null;

  const root = document.createElement("div");
  root.className = "backdrop";
  root.innerHTML = `
    <div class="panel" role="dialog" aria-modal="true">
      <header>
        <img class="logo" alt="">
        <div>
          <h1>Tab History</h1>
          <p>切り替え履歴</p>
        </div>
      </header>
      <ul id="list"></ul>
      <p id="empty">まだ履歴がありません。タブを切り替えるとここに溜まります。</p>
      <footer>
        <span><kbd>J</kbd> 戻る</span>
        <span><kbd>K</kbd> 進む</span>
        <span><kbd>Enter</kbd> 移動</span>
        <span><kbd>Esc</kbd> 閉じる</span>
      </footer>
    </div>
  `;
  const logo = root.querySelector(".logo");
  logo.src = chrome.runtime.getURL("icons/icon48.png");

  const listEl = root.querySelector("#list");
  const emptyEl = root.querySelector("#empty");

  function hostFromUrl(url) {
    try {
      return new URL(url).hostname || url;
    } catch {
      return url;
    }
  }

  function close() {
    window.__tabHistoryTeardown?.();
  }

  function applyState(state) {
    items = state?.items || [];
    selectedIndex = Number.isInteger(state?.selectedIndex) ? state.selectedIndex : items.length - 1;
    currentIndex = selectedIndex;
    render();
  }

  function historyIndexFromVisual(visualIndex) {
    return items.length - 1 - visualIndex;
  }

  function visualIndexFromHistory(historyIndex) {
    return items.length - 1 - historyIndex;
  }

  function render() {
    listEl.replaceChildren();
    emptyEl.hidden = items.length > 0;
    [...items].reverse().forEach((item, visualIndex) => {
      const index = historyIndexFromVisual(visualIndex);
      const button = document.createElement("button");
      button.type = "button";
      button.className = "item";
      if (index === selectedIndex) button.classList.add("selected");
      if (index === currentIndex) button.classList.add("current");

      const icon = document.createElement("img");
      icon.className = "favicon";
      icon.alt = "";
      icon.src = item.favIconUrl || chrome.runtime.getURL("icons/icon16.png");
      icon.addEventListener("error", () => {
        icon.src = chrome.runtime.getURL("icons/icon16.png");
      });

      const text = document.createElement("div");
      text.className = "text";
      const title = document.createElement("div");
      title.className = "title";
      title.textContent = item.title;
      const hostname = document.createElement("div");
      hostname.className = "host";
      hostname.textContent = hostFromUrl(item.url);
      text.append(title, hostname);
      button.append(icon, text);
      button.addEventListener("click", () => select(index));
      button.addEventListener("mouseenter", () => {
        selectedIndex = index;
        syncSelection();
      });
      listEl.append(button);
    });
    syncSelection();
  }

  function syncSelection() {
    [...listEl.children].forEach((button, visualIndex) => {
      button.classList.toggle("selected", historyIndexFromVisual(visualIndex) === selectedIndex);
    });
    listEl.children[visualIndexFromHistory(selectedIndex)]?.scrollIntoView({ block: "nearest" });
  }

  function move(delta) {
    if (items.length === 0) return;
    const next = selectedIndex + delta;
    if (next < 0 || next >= items.length) return;
    selectedIndex = next;
    syncSelection();
  }

  async function select(index = selectedIndex) {
    if (index < 0 || index >= items.length) return;
    await chrome.runtime.sendMessage({ type: "select", index });
    close();
  }

  function onKeyDown(event) {
    const key = event.key;
    if (event.altKey || event.metaKey || event.ctrlKey) {
      if (key === "j" || key === "J" || key === "k" || key === "K" || key === "Escape") {
        event.preventDefault();
        event.stopPropagation();
      }
      return;
    }
    if (key === "ArrowDown" || key === "j" || key === "J") {
      event.preventDefault();
      event.stopPropagation();
      move(-1);
    } else if (key === "ArrowUp" || key === "k" || key === "K") {
      event.preventDefault();
      event.stopPropagation();
      move(1);
    } else if (key === "Enter") {
      event.preventDefault();
      event.stopPropagation();
      select();
    } else if (key === "Escape") {
      event.preventDefault();
      event.stopPropagation();
      close();
    }
  }

  root.addEventListener("click", (event) => {
    if (event.target === root) close();
  });
  document.addEventListener("keydown", onKeyDown, true);

  fetch(chrome.runtime.getURL("overlay.css"))
    .then((response) => response.text())
    .then((css) => {
      const style = document.createElement("style");
      style.textContent = css;
      shadow.append(style, root);
    });

  port = chrome.runtime.connect({ name: "picker" });
  port.onMessage.addListener((message) => {
    if (message.type === "state") applyState(message);
    else if (message.type === "move") move(message.delta);
    else if (message.type === "close") close();
  });
  port.postMessage({ type: "ready" });
  chrome.runtime.sendMessage({ type: "getState" }).then(applyState).catch(() => {});

  window.__tabHistoryTeardown = () => {
    document.removeEventListener("keydown", onKeyDown, true);
    port?.disconnect();
    host.remove();
    window.__tabHistoryTeardown = null;
  };
})();
