const MAX_HISTORY = 100;

let history = [];
let pointer = -1;
let navigating = false;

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
}

async function navigateTo(tabId) {
  navigating = true;
  try {
    await chrome.tabs.update(tabId, { active: true });
    const tab = await chrome.tabs.get(tabId);
    await chrome.windows.update(tab.windowId, { focused: true });
  } catch {
    removeTabFromHistory(tabId);
    navigating = false;
    return false;
  }
  setTimeout(() => { navigating = false; }, 100);
  return true;
}

function removeTabFromHistory(tabId) {
  const indices = [];
  for (let i = history.length - 1; i >= 0; i--) {
    if (history[i] === tabId) indices.push(i);
  }

  for (const idx of indices) {
    history.splice(idx, 1);
    if (pointer >= idx && pointer > 0) pointer--;
  }

  if (pointer >= history.length) pointer = history.length - 1;
  if (pointer < 0 && history.length > 0) pointer = 0;
}

async function goBack() {
  if (pointer <= 0) return;

  let target = pointer - 1;
  while (target >= 0) {
    const success = await navigateTo(history[target]);
    if (success) {
      pointer = target;
      return;
    }
    target--;
  }
}

async function goForward() {
  if (pointer >= history.length - 1) return;

  let target = pointer + 1;
  while (target < history.length) {
    const success = await navigateTo(history[target]);
    if (success) {
      pointer = target;
      return;
    }
    target++;
  }
}

chrome.tabs.onActivated.addListener(({ tabId }) => {
  if (navigating) return;
  addToHistory(tabId);
});

chrome.tabs.onRemoved.addListener((tabId) => {
  removeTabFromHistory(tabId);
});

chrome.commands.onCommand.addListener((command) => {
  if (command === "go-back") goBack();
  else if (command === "go-forward") goForward();
});

chrome.runtime.onInstalled.addListener(async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (tab) addToHistory(tab.id);
});
