# Chrome ウェブストア提出用メモ

ダッシュボードにそのまま貼れる文面です。提出用 zip は `store/tab-history-1.0.0.zip`。

公開 URL: https://chrome.google.com/webstore/devconsole  
料金: デベロッパー登録 $5（初回のみ）

## 1. パッケージ

1. [デベロッパー ダッシュボード](https://chrome.google.com/webstore/devconsole) で「新しいアイテム」
2. `store/tab-history-1.0.0.zip` をアップロード
3. 以下を入力して下書き保存

## 2. Store listing

**Language:** Japanese（必要なら English も追加）

**Name:** Tab History

**Summary（短い説明 / 132文字以内）:**  
タブの切り替え履歴をショートカットで前後に移動。⌘J / ⌘K（Windows は Ctrl+J / Ctrl+K）。

English summary:  
Navigate back and forward through your tab switching history with ⌘J / ⌘K (Ctrl+J / Ctrl+K on Windows).

**Category:** Productivity

**Detailed description（日本語）:**

```
タブの切り替え履歴を、キーボードショートカットで前後に移動できます。ブラウザの「戻る / 進む」と同じ感覚です。

■ 使い方
1. 拡張機能をインストールする
2. chrome://extensions/shortcuts を開く
3. 「前のタブに戻る」に ⌘J（Windows / Linux は Ctrl+J）、「次のタブに進む」に ⌘K（Ctrl+K）を割り当てる
4. タブを切り替えたあと、ショートカットで履歴をたどる

Chrome 本体が ⌘J（ダウンロード）と ⌘K（検索）を使っている場合、インストール時にショートカットが空欄のままになることがあります。そのときは上記の shortcuts 画面で割り当ててください。既存の割り当てはいつでも変更できます。

■ 動き
• タブを切り替えるたびに履歴へ追加
• 手動で別タブへ移ると、今の位置より先の履歴は消える（ブラウザの進む履歴と同じ）
• 閉じたタブは履歴から自動で除去
• 履歴は最大 100 件、ブラウザを終了すると消える

■ プライバシー
ページの URL・タイトル・内容は読みません。端末内にタブ ID だけを保存し、外部へは送信しません。
```

**Detailed description（English, optional locale）:**

```
Move back and forward through the tabs you recently switched to. Same idea as the browser Back / Forward buttons, but for tabs.

How to use
1. Install the extension
2. Open chrome://extensions/shortcuts
3. Assign Back to ⌘J (Ctrl+J on Windows / Linux) and Forward to ⌘K (Ctrl+K)
4. Switch tabs as usual, then use the shortcuts to walk the history

Chrome already uses ⌘J (Downloads) and ⌘K (Search) on Mac, so the suggested shortcuts may be left blank after install. Set them on the shortcuts page. You can change them anytime.

Behavior
• Each tab switch is added to the history
• Switching tabs manually clears the forward history, like browser navigation
• Closed tabs are removed automatically
• History keeps up to 100 entries and is cleared when the browser session ends

Privacy
Tab History does not read page URLs, titles, or content. Only tab IDs stay on your device. Nothing is sent to a server.
```

## 3. Graphic assets

| 用途 | ファイル | サイズ |
|------|----------|--------|
| Store icon | `icons/icon128.png` | 128×128 |
| Screenshot 1 | `store/assets/screenshot-1.png` | 1280×800 |
| Screenshot 2 | `store/assets/screenshot-2.png` | 1280×800 |
| Screenshot 3 | `store/assets/screenshot-3.png` | 1280×800 |
| Small promo tile | `store/assets/promo-small.png` | 440×280 |
| Marquee (任意) | `store/assets/promo-marquee.png` | 1400×560 |

## 4. Additional fields

- **Homepage URL:** https://github.com/borzoicbeing/tab-history
- **Support URL:** https://github.com/borzoicbeing/tab-history/issues
- **Official URL:** 未設定でよい（Search Console 確認が必要）
- **Mature content:** オフ

## 5. Privacy practices

**Single purpose:**  
Let users move back and forward through the tabs they recently switched to using keyboard shortcuts.

（日本語で書く場合）最近切り替えたタブの履歴を、キーボードショートカットで前後に移動できるようにする。

**Permission justification — storage:**  
Keeps the in-memory tab-ID history available if Chrome restarts the extension service worker. Only numeric tab IDs are stored, locally, in chrome.storage.session. They are cleared when the browser session ends.

**Remote code:**  
No, I am not using remote code.

**Data usage checkboxes:**  
すべて未チェック（ユーザーデータは収集しない）。  
タブ ID は Chrome 内部の識別子であり、URL・タイトル・閲覧履歴は扱わない。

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
⌘J / ⌘K は Chrome 本体ショートカットと衝突することがあるので、ストア説明の shortcuts 案内は消さないこと。
