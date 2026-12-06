# MONOの全画面レビュー

対象はRG35XX H / Andromeda 2606.0 / 640×480です。以下はパッケージの設定を使ったPC上の静的プレビューです。実機画面の取得と同一視せず、ドラフトPRの最新HEADをレビューしてください。

![全画面一覧](mono-contact-sheet.png)

[選択状態の比較](M02-selection-states.png) · [ヘッダー状態の比較](M02-header-states.png) · [スクリーンセーバーGIF](M12-screensaver.gif) · [設定・素材参照](render-references.json) · [レビュー台帳](review-log.md)

| ID | 画面 |
| --- | --- |
| M01 | [起動画面](M01-boot.png) |
| M02 | [メインメニュー](M02-main-menu.png) |
| M03 | [ゲーム機種選択](M03-system-selection.png) |
| M04 | [ゲーム一覧](M04-game-list.png) |
| M05 | [コレクション](M05-collection.png) |
| M06 | [履歴](M06-history.png) |
| M07 | [アプリ](M07-applications.png) |
| M08 | [設定](M08-settings.png) |
| M09 | [情報](M09-information.png) |
| M10 | [ゲーム詳細情報](M10-game-details.png) |
| M11 | [ダイアログ](M11-dialogue.png) |
| M12 | [スクリーンセーバー](M12-screensaver.png) |
| M13 | [再起動](M13-reboot.png) |
| M14 | [終了](M14-shutdown.png) |
| M15 | [充電](M15-charge.png) |

## 素材と実装との差

配色・文字設定・リストや余白の設定は候補パッケージから読み込みます。公開条件が確定していないパッケージの画像・グリフ・動画と標準テーマのフォールバック画像を使わず、記号グリフ、起動・電源用の代替カード、独自作成の8秒サンプルに置き換えました。M01とM15は起動画像の流用経路を示す同一の代替画像です。M12のGIFは再生確認用の代替で、実装済み動画の演出評価には使えません。

両テーマのゲーム名・アートは共通のダミーデータです。公式Noto Sans JPは文字描画だけに使いました。TTFは同梱していません。LVGLとの差、メニュー情報・文字の省略、フッター操作、動作・起動・動画の実機検証状況は[共通のプレビュー手順](https://github.com/enikumaah1988/muos-rg35xxh-personal-config/tree/implementation-preparation/docs/preview-guide.md)を参照してください。

## 再生成

[公開プレビューの生成手順](https://github.com/enikumaah1988/muos-rg35xxh-personal-config/tree/implementation-preparation/docs/github-review-workflow.md)の公開入力を使用します。画像と動画の差し替えはレビュー入力だけに適用し、実装済みパッケージの構成やデザインは変更していません。

## ライセンス確認

MustardOSはGPLv3を掲示し、公式資料は画像フォールバックを説明しています。実機収録の各画像・改変素材まで個別に適用できる根拠は揃っていません。Font SoftwareのOFL条件と、そのフォントで描画したPNGの条件を区別しています。[MustardOS利用条件](https://muos.dev/docs/tou) · [公式テーマリポジトリ](https://github.com/MustardOS/theme) · [OFL FAQ](https://openfontlicense.org/ofl-faq/)
