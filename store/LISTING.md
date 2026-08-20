# Chrome ウェブストア提出用メモ

ダッシュボードにそのまま貼れる文面です。提出用 zip は `store/tab-history-1.1.0.zip`。

公開 URL: https://chrome.google.com/webstore/devconsole  
料金: デベロッパー登録 $5（初回のみ）

## 1. パッケージ

1. [デベロッパー ダッシュボード](https://chrome.google.com/webstore/devconsole) で「新しいアイテム」
2. `store/tab-history-1.1.0.zip` をアップロード
3. 以下を入力して下書き保存

## 2. Store listing

**Language:** Japanese（必要なら English も追加）

**Name:** Tab History

**Summary（短い説明 / 132文字以内）:**  
タブの切り替え履歴を ⌥J / ⌥K で前後に移動。⌥⇧J で一覧から選べます。

English summary:  
Move back and forward through tab history with Alt+J / Alt+K. Open the list with Alt+Shift+J.

**Category:** Productivity

**Detailed description（日本語）:**

```
タブの切り替え履歴を、キーボードショートカットで前後に移動できます。ブラウザの「戻る / 進む」と同じ感覚です。履歴一覧から選ぶこともできます。

■ ショートカット
• 戻る: ⌥J（Windows / Linux は Alt+J）
• 進む: ⌥K（Alt+K）
• 履歴一覧: ⌥⇧J（Alt+Shift+J）またはツールバーアイコン

一覧では J / K または矢印で上下、Enter でそのタブへ移動、Esc で閉じます。

⌘J（ダウンロード）と ⌘K（検索）は Chrome 本体が使うため、デフォルトにはしていません。chrome://extensions/shortcuts でいつでも変更できます。

■ 動き
• タブを切り替えるたびに履歴へ追加
• 手動で別タブへ移ると、今の位置より先の履歴は消える（ブラウザの進む履歴と同じ）
• 閉じたタブは履歴から自動で除去
• 履歴は最大 100 件、ブラウザを終了すると消える

■ プライバシー
履歴一覧を出すために、開いているタブのタイトルと URL を端末内だけで読みます。外部へは送信しません。
```

**Detailed description（English, optional locale）:**

```
Move back and forward through the tabs you recently switched to. Same idea as the browser Back / Forward buttons, but for tabs. You can also pick from a history list.

Shortcuts
• Back: Alt+J (Option+J on Mac)
• Forward: Alt+K
• History list: Alt+Shift+J, or the toolbar icon

In the list, use J / K or the arrow keys to move, Enter to switch, Esc to close.

Chrome already uses Cmd+J (Downloads) and Cmd+K (Search), so those are not the defaults. Change shortcuts anytime at chrome://extensions/shortcuts.

Behavior
• Each tab switch is added to the history
• Switching tabs manually clears the forward history, like browser navigation
• Closed tabs are removed automatically
• History keeps up to 100 entries and is cleared when the browser session ends

Privacy
Tab titles and URLs are read only on your device so the picker can show them. Nothing is sent to a server.
```

## 3. Graphic assets

| 用途 | ファイル | サイズ |
|------|----------|--------|
| Store icon | `icons/icon128.png` | 128×128 |
| Screenshot 1 | `store/assets/screenshot-1.png` | 1280×800 |
| Screenshot 2 | `store/assets/screenshot-2.png` | 1280×800 |
| Screenshot 3 | `store/assets/screenshot-3.png` | 1280×800 |
| Screenshot 4 | `store/assets/screenshot-4.png` | 1280×800 |
| Small promo tile | `store/assets/promo-small.png` | 440×280 |
| Marquee (任意) | `store/assets/promo-marquee.png` | 1400×560 |

## 4. Additional fields

- **Homepage URL:** https://github.com/borzoicbeing/tab-history
- **Support URL:** https://github.com/borzoicbeing/tab-history/issues
- **Official URL:** 未設定でよい（Search Console 確認が必要）
- **Mature content:** オフ

## 5. Privacy practices

**Single purpose:**  
Let users move back and forward through the tabs they recently switched to using keyboard shortcuts or a history picker.

**Permission justification — storage:**  
Keeps the in-memory tab-ID history available if Chrome restarts the extension service worker. Only numeric tab IDs are stored, locally, in chrome.storage.session. They are cleared when the browser session ends.

**Permission justification — tabs:**  
Needed to switch to a tab in the history and to show that tab's title, URL, and favicon in the history picker. Tab History does not send this data off the device.

**Remote code:**  
No, I am not using remote code.

**Data usage checkboxes:**  
履歴一覧表示のため、タブのタイトル / URL を端末内で扱う。外部送信はしない。  
「Web browsing activity」相当を端末内利用として開示する。送信・販売はしない。

認定チェック:
- Not sold or transferred to third parties
- Not used for unrelated purposes
- 限られた利用（Limited Use）に同意

**Privacy policy URL:**  
https://github.com/borzoicbeing/tab-history/blob/main/PRIVACY.md

## 6. Distribution

- Visibility: Public
- Regions: すべての地域（または Japan のみ）

## 7. 公開

「審査のため送信」→ 通常数時間〜数日。
