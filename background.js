const MAX_HISTORY = 100;

let history = [];
let pointer = -1;
let navigating = false;
let pickerPort = null;
let pickerWindowId = null;

async function saveState() {
  try {
    await chrome.storage?.session?.set({ state: { history, pointer } });
  } catch {}
}

async function restoreState() {
  try {
    const result = await chrome.storage?.session?.get("state");
    if (result?.state) {
      history = result.state.history;
      pointer = result.state.pointer;
    }
  } catch {}
}

function isOwnUrl(url = "") {
  return url.startsWith(`chrome-extension://${chrome.runtime.id}/`);
}

function addToHistory(tabId) {
  if (pointer < history.length - 1) {
    history = history.slice(0, pointer + 1);
  }

  if (history[history.length - 1] === tabId) return;

  history.push(tabId);

  if (history.length > MAX_HISTORY) {
    history = history.slice(history.length - MAX_HISTORY);
  }

  pointer = history.length - 1;
  saveState();
}

async function navigateTo(tabId) {
  navigating = true;
  try {
    await chrome.tabs.update(tabId, { active: true });
    const tab = await chrome.tabs.get(tabId);
    await chrome.windows.update(tab.windowId, { focused: true });
  } catch (e) {
    removeTabFromHistory(tabId);
    navigating = false;
    return false;
  }
  setTimeout(() => { navigating = false; }, 100);
  return true;
}

function removeTabFromHistory(tabId) {
  const currentId = history[pointer];
  history = history.filter((id) => id !== tabId);
  pointer = history.lastIndexOf(currentId);
  if (pointer < 0) pointer = history.length - 1;
  saveState();
}

async function compactHistory() {
  const currentId = history[pointer];
  const next = [];

  for (const id of history) {
    try {
      const tab = await chrome.tabs.get(id);
      if (isOwnUrl(tab.url)) continue;
      next.push(id);
    } catch {}
  }

  history = next;
  pointer = history.lastIndexOf(currentId);
  if (pointer < 0) pointer = history.length - 1;
  await saveState();
}

async function goBack() {
  if (pickerPort) {
    pickerPort.postMessage({ type: "move", delta: -1 });
    return;
  }
  if (pointer <= 0) return;

  let target = pointer - 1;
  while (target >= 0) {
    const success = await navigateTo(history[target]);
    if (success) {
      pointer = target;
      saveState();
      return;
    }
    target--;
  }
}

async function goForward() {
  if (pickerPort) {
    pickerPort.postMessage({ type: "move", delta: 1 });
    return;
  }
  if (pointer >= history.length - 1) return;

  let target = pointer + 1;
  while (target < history.length) {
    const success = await navigateTo(history[target]);
    if (success) {
      pointer = target;
      saveState();
      return;
    }
    target++;
  }
}

async function selectHistoryIndex(index) {
  if (index < 0 || index >= history.length) return false;
  const success = await navigateTo(history[index]);
  if (success) {
    pointer = index;
    saveState();
  }
  return success;
}

async function getPickerState() {
  await compactHistory();

  const items = [];
  for (const id of history) {
    try {
      const tab = await chrome.tabs.get(id);
      items.push({
        tabId: tab.id,
        title: tab.title || tab.url || `Tab ${tab.id}`,
        url: tab.url || "",
        favIconUrl: tab.favIconUrl || "",
      });
    } catch {
      items.push({
        tabId: id,
        title: "Closed tab",
        url: "",
        favIconUrl: "",
      });
    }
  }

  return { items, selectedIndex: pointer };
}

async function openPicker() {
  if (pickerWindowId != null) {
    try {
      await chrome.windows.update(pickerWindowId, { focused: true });
      return;
    } catch {
      pickerWindowId = null;
    }
  }

  const current = await chrome.windows.getLastFocused({
    windowTypes: ["normal"],
  }).catch(() => null);

  const width = 400;
  const height = 560;
  const left = Math.round((current?.left ?? 200) + ((current?.width ?? 1200) - width) / 2);
  const top = Math.round((current?.top ?? 80) + ((current?.height ?? 800) - height) / 3);

  const win = await chrome.windows.create({
    url: chrome.runtime.getURL("picker.html"),
    type: "popup",
    focused: true,
    width,
    height,
    left,
    top,
  });
  pickerWindowId = win.id;
}

chrome.tabs.onActivated.addListener(async ({ tabId }) => {
  if (navigating) return;
  try {
    const tab = await chrome.tabs.get(tabId);
    if (isOwnUrl(tab.url)) return;
  } catch {
    return;
  }
  addToHistory(tabId);
});

chrome.tabs.onRemoved.addListener((tabId) => {
  removeTabFromHistory(tabId);
});

chrome.windows.onRemoved.addListener((id) => {
  if (id === pickerWindowId) pickerWindowId = null;
});

chrome.action.onClicked.addListener(() => {
  openPicker();
});

chrome.commands.onCommand.addListener((command) => {
  if (command === "history-back") goBack();
  else if (command === "history-forward") goForward();
  else if (command === "history-picker") openPicker();
});

chrome.runtime.onConnect.addListener((port) => {
  if (port.name !== "picker") return;
  pickerPort = port;

  port.onMessage.addListener(async (message) => {
    if (message.type === "ready") {
      try {
        port.postMessage({ type: "state", ...(await getPickerState()) });
      } catch (error) {
        port.postMessage({ type: "state", items: [], selectedIndex: -1 });
      }
    } else if (message.type === "select") {
      await selectHistoryIndex(message.index);
    }
  });

  port.onDisconnect.addListener(() => {
    if (pickerPort === port) pickerPort = null;
  });
});

chrome.runtime.onMessage.addListener((message, _sender, sendResponse) => {
  if (message.type === "getState") {
    getPickerState().then(sendResponse).catch(() => {
      sendResponse({ items: [], selectedIndex: -1 });
    });
    return true;
  }
  if (message.type === "select") {
    selectHistoryIndex(message.index).then(sendResponse);
    return true;
  }
  return false;
});

async function missingCommandNames() {
  const commands = await chrome.commands.getAll();
  return commands
    .filter((command) => command.name === "history-back" || command.name === "history-forward")
    .filter((command) => !command.shortcut)
    .map((command) => command.name);
}

chrome.runtime.onInstalled.addListener(async (details) => {
  if (details.reason !== "install") return;
  const missing = await missingCommandNames();
  if (missing.length === 0) return;
  chrome.tabs.create({ url: "chrome://extensions/shortcuts" });
});

restoreState().then(async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (tab && !isOwnUrl(tab.url)) addToHistory(tab.id);
});
