# Privacy Policy — Tab History

Last updated: 2026-08-20

Tab History is a Chrome extension that lets you move back and forward through the tabs you recently switched to.

## What data is handled

Tab History stores Chrome tab IDs (internal numeric identifiers) so it can restore your place in the tab-switching history.

When you open the history picker, it also reads the title, URL, and favicon of those tabs so the list can show which site each entry is. This happens only on your device.

It does **not** transmit:

- page URLs, titles, or content
- browsing history
- cookies, passwords, or form data
- personal information
- analytics or usage telemetry

## Where data is stored

Tab IDs are kept locally in `chrome.storage.session` on your device. Titles and URLs are read on demand to render the picker and are not written to long-term storage.

Session storage is cleared when the browser session ends, or when the extension is disabled, reloaded, or updated.

Nothing is sent to a server. The extension has no network access.

## Sharing

Tab History does not sell, share, or transfer data to third parties.

## Permissions

- **storage** — keep the local tab-ID history available if Chrome restarts the extension's background worker.
- **tabs** — read tab titles, URLs, and favicons to display the history picker. Tab IDs are also used to switch to a selected tab.
- **scripting / activeTab** — draw the history picker as an overlay on the current tab. Page content is not read or changed.

## Contact

Questions: open an issue at [github.com/borzoicbeing/tab-history](https://github.com/borzoicbeing/tab-history).

---

# プライバシーポリシー — Tab History

最終更新: 2026-08-20

Tab History は、最近切り替えたタブの履歴をショートカットで前後に移動するための Chrome 拡張機能です。

## 取り扱うデータ

タブ切り替え履歴を復元するため、Chrome のタブ ID（内部的な数値）を保存します。

履歴一覧を開いたときは、各タブのタイトル・URL・ファビコンを端末内で読み、リストに表示します。

次の情報は外部へ送信しません。

- ページの URL、タイトル、内容
- 閲覧履歴
- Cookie、パスワード、フォーム入力
- 個人情報
- アクセス解析や利用状況

## 保存場所

タブ ID は端末内の `chrome.storage.session` にだけ保存されます。タイトルと URL は一覧表示のときだけ読み、長期保存はしません。

ブラウザを終了したとき、または拡張機能を無効化・再読み込み・更新したときにセッション保存は消去されます。

サーバーへの送信はありません。この拡張機能はネットワーク通信を行いません。

## 共有

データを第三者に販売・共有・提供することはありません。

## 権限

- **storage** — Chrome がバックグラウンド処理を再起動しても、端末内のタブ ID 履歴を保持するため。
- **tabs** — 履歴一覧にタイトル・URL・ファビコンを出すため。選択したタブへの移動にも使います。
- **scripting / activeTab** — 今見ているタブの上に履歴一覧を重ねて出すため。ページ内容は読みません。

## 問い合わせ

[github.com/borzoicbeing/tab-history](https://github.com/borzoicbeing/tab-history) の Issue へどうぞ。
