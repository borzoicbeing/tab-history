const MAX_HISTORY = 100;

let history = [];
let pointer = -1;
let navigating = false;

console.log("[TabHistory] Service Worker started");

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
      console.log("[TabHistory] State restored:", { history, pointer });
    }
  } catch {}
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
  console.log("[TabHistory] Added tab:", tabId, "| history:", [...history], "| pointer:", pointer);
}

async function navigateTo(tabId) {
  console.log("[TabHistory] Navigating to tab:", tabId);
  navigating = true;
  try {
    await chrome.tabs.update(tabId, { active: true });
    const tab = await chrome.tabs.get(tabId);
    await chrome.windows.update(tab.windowId, { focused: true });
    console.log("[TabHistory] Navigation success:", tabId);
  } catch (e) {
    console.warn("[TabHistory] Navigation failed:", tabId, e.message);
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
  saveState();
  if (indices.length > 0) {
    console.log("[TabHistory] Removed tab:", tabId, "| history:", [...history], "| pointer:", pointer);
  }
}

async function goBack() {
  console.log("[TabHistory] goBack called | pointer:", pointer, "| history length:", history.length);
  if (pointer <= 0) {
    console.log("[TabHistory] goBack: already at start, nothing to do");
    return;
  }

  let target = pointer - 1;
  while (target >= 0) {
    const success = await navigateTo(history[target]);
    if (success) {
      pointer = target;
      saveState();
      console.log("[TabHistory] goBack: moved to pointer:", pointer);
      return;
    }
    target--;
  }
  console.log("[TabHistory] goBack: no valid tab found");
}

async function goForward() {
  console.log("[TabHistory] goForward called | pointer:", pointer, "| history length:", history.length);
  if (pointer >= history.length - 1) {
    console.log("[TabHistory] goForward: already at end, nothing to do");
    return;
  }

  let target = pointer + 1;
  while (target < history.length) {
    const success = await navigateTo(history[target]);
    if (success) {
      pointer = target;
      saveState();
      console.log("[TabHistory] goForward: moved to pointer:", pointer);
      return;
    }
    target++;
  }
  console.log("[TabHistory] goForward: no valid tab found");
}

chrome.tabs.onActivated.addListener(({ tabId }) => {
  if (navigating) {
    console.log("[TabHistory] onActivated skipped (navigating):", tabId);
    return;
  }
  console.log("[TabHistory] onActivated:", tabId);
  addToHistory(tabId);
});

chrome.tabs.onRemoved.addListener((tabId) => {
  removeTabFromHistory(tabId);
});

chrome.commands.onCommand.addListener((command) => {
  console.log("[TabHistory] Command received:", command);
  if (command === "go-back") goBack();
  else if (command === "go-forward") goForward();
});

console.log("[TabHistory] Listeners registered");

restoreState().then(async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (tab) {
    console.log("[TabHistory] Initial tab:", tab.id);
    addToHistory(tab.id);
  }
});
