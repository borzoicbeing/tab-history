# Privacy Policy — Tab History

Last updated: 2026-08-20

Tab History is a Chrome extension that lets you move back and forward through the tabs you recently switched to.

## What data is handled

Tab History stores only Chrome tab IDs (internal numeric identifiers) so it can restore your place in the tab-switching history.

It does **not** read, store, or transmit:

- page URLs, titles, or content
- browsing history
- cookies, passwords, or form data
- personal information
- analytics or usage telemetry

## Where data is stored

Tab IDs are kept locally in `chrome.storage.session` on your device. This storage is cleared when the browser session ends, or when the extension is disabled, reloaded, or updated.

Nothing is sent to a server. The extension has no network access.

## Sharing

Tab History does not sell, share, or transfer data to third parties.

## Permissions

- **storage** — used only to keep the local tab-ID history available if Chrome restarts the extension's background worker.

The extension does not request the `tabs` permission and cannot read page URLs or titles.

## Contact

Questions: open an issue at [github.com/borzoicbeing/tab-history](https://github.com/borzoicbeing/tab-history).

---

# プライバシーポリシー — Tab History

最終更新: 2026-08-20

Tab History は、最近切り替えたタブの履歴をショートカットで前後に移動するための Chrome 拡張機能です。

## 取り扱うデータ

タブ切り替え履歴を復元するため、Chrome のタブ ID（内部的な数値）のみを保存します。

次の情報は読み取り・保存・送信しません。

- ページの URL、タイトル、内容
- 閲覧履歴
- Cookie、パスワード、フォーム入力
- 個人情報
- アクセス解析や利用状況の送信

## 保存場所

タブ ID は端末内の `chrome.storage.session` にだけ保存されます。ブラウザを終了したとき、または拡張機能を無効化・再読み込み・更新したときに消去されます。

サーバーへの送信はありません。この拡張機能はネットワーク通信を行いません。

## 共有

データを第三者に販売・共有・提供することはありません。

## 権限

- **storage** — Chrome がバックグラウンド処理を再起動しても、端末内のタブ ID 履歴を保持するためだけに使います。

`tabs` 権限は要求せず、ページの URL やタイトルは読めません。

## 問い合わせ

[github.com/borzoicbeing/tab-history](https://github.com/borzoicbeing/tab-history) の Issue へどうぞ。
