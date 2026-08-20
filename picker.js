const listEl = document.getElementById("list");
const emptyEl = document.getElementById("empty");
const isDemo = new URLSearchParams(location.search).has("demo");

let items = [];
let selectedIndex = -1;
let currentIndex = -1;
let port = null;

function hostFromUrl(url) {
  try {
    return new URL(url).hostname || url;
  } catch {
    return url;
  }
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
    icon.src = item.favIconUrl || "icons/icon16.png";
    icon.referrerPolicy = "no-referrer";
    icon.addEventListener("error", () => {
      icon.src = "icons/icon16.png";
    });

    const text = document.createElement("div");
    text.className = "text";

    const title = document.createElement("div");
    title.className = "title";
    title.textContent = item.title;

    const host = document.createElement("div");
    host.className = "host";
    host.textContent = hostFromUrl(item.url);

    text.append(title, host);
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
  const buttons = [...listEl.children];
  buttons.forEach((button, visualIndex) => {
    button.classList.toggle("selected", historyIndexFromVisual(visualIndex) === selectedIndex);
  });
  buttons[visualIndexFromHistory(selectedIndex)]?.scrollIntoView({ block: "nearest" });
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
  if (isDemo) return;
  try {
    await chrome.runtime.sendMessage({ type: "select", index });
  } catch {
    port?.postMessage({ type: "select", index });
  }
  window.close();
}

async function loadState() {
  try {
    const state = await chrome.runtime.sendMessage({ type: "getState" });
    if (state) applyState(state);
  } catch {}
}

function bindPort() {
  port = chrome.runtime.connect({ name: "picker" });
  port.onMessage.addListener((message) => {
    if (message.type === "state") applyState(message);
    else if (message.type === "move") move(message.delta);
  });
  port.postMessage({ type: "ready" });
}

function loadDemo() {
  applyState({
    selectedIndex: 1,
    items: [
      { title: "Pull request #128 review", url: "https://github.com/borzoicbeing/tab-history", favIconUrl: "https://www.google.com/s2/favicons?domain=github.com&sz=32" },
      { title: "仕様メモ / Tab switcher", url: "https://www.notion.so", favIconUrl: "https://www.google.com/s2/favicons?domain=notion.so&sz=32" },
      { title: "Inbox (32)", url: "https://mail.google.com", favIconUrl: "https://www.google.com/s2/favicons?domain=mail.google.com&sz=32" },
      { title: "Stack Overflow", url: "https://stackoverflow.com", favIconUrl: "https://www.google.com/s2/favicons?domain=stackoverflow.com&sz=32" },
      { title: "カレンダー", url: "https://calendar.google.com", favIconUrl: "https://www.google.com/s2/favicons?domain=calendar.google.com&sz=32" },
    ],
  });
}

document.addEventListener("keydown", (event) => {
  const key = event.key;
  if (event.altKey || event.metaKey || event.ctrlKey) {
    if (key === "j" || key === "J" || key === "k" || key === "K") {
      event.preventDefault();
    }
    return;
  }
  if (key === "ArrowDown" || key === "j" || key === "J") {
    event.preventDefault();
    move(-1);
  } else if (key === "ArrowUp" || key === "k" || key === "K") {
    event.preventDefault();
    move(1);
  } else if (key === "Enter") {
    event.preventDefault();
    select();
  } else if (key === "Escape") {
    event.preventDefault();
    window.close();
  }
});

async function showShortcutHint() {
  if (isDemo || !chrome.commands?.getAll) return;
  const commands = await chrome.commands.getAll();
  const missing = commands.some((command) => {
    return (command.name === "history-back" || command.name === "history-forward") && !command.shortcut;
  });
  const hint = document.getElementById("shortcut-hint");
  if (!missing) return;
  hint.hidden = false;
  hint.addEventListener("click", (event) => {
    event.preventDefault();
    chrome.tabs.create({ url: "chrome://extensions/shortcuts" });
  });
}

if (isDemo) loadDemo();
else {
  emptyEl.hidden = false;
  bindPort();
  loadState();
  showShortcutHint();
}
