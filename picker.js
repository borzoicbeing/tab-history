const listEl = document.getElementById("list");
const emptyEl = document.getElementById("empty");

let items = [];
let selectedIndex = -1;
let currentIndex = -1;

const port = chrome.runtime.connect({ name: "picker" });

function hostFromUrl(url) {
  try {
    return new URL(url).hostname || url;
  } catch {
    return url;
  }
}

function render() {
  listEl.replaceChildren();
  emptyEl.hidden = items.length > 0;

  items.forEach((item, index) => {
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
  buttons.forEach((button, index) => {
    button.classList.toggle("selected", index === selectedIndex);
  });
  buttons[selectedIndex]?.scrollIntoView({ block: "nearest" });
}

function move(delta) {
  if (items.length === 0) return;
  const next = selectedIndex + delta;
  if (next < 0 || next >= items.length) return;
  selectedIndex = next;
  syncSelection();
}

function select(index = selectedIndex) {
  if (index < 0 || index >= items.length) return;
  port.postMessage({ type: "select", index });
  window.close();
}

port.onMessage.addListener((message) => {
  if (message.type === "state") {
    items = message.items || [];
    selectedIndex = Number.isInteger(message.selectedIndex) ? message.selectedIndex : items.length - 1;
    currentIndex = selectedIndex;
    render();
  } else if (message.type === "move") {
    move(message.delta);
  }
});

document.addEventListener("keydown", (event) => {
  const key = event.key;
  if (event.altKey || event.metaKey || event.ctrlKey) {
    if (key === "j" || key === "J" || key === "k" || key === "K") {
      event.preventDefault();
    }
    return;
  }
  if (key === "ArrowUp" || key === "j" || key === "J") {
    event.preventDefault();
    move(-1);
  } else if (key === "ArrowDown" || key === "k" || key === "K") {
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

port.postMessage({ type: "ready" });
