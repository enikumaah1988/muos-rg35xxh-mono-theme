# MONOの静的プレビュー

入力はRG35XX Hの640×480用MONO試作パッケージです。M01〜M15と選択・ヘッダー状態をローカルに生成しました。メインは既存のリスト、ゲーム一覧は幅352px・9行相当です。実機同梱素材や出所の未確定な改変素材を含む画像、比較画像、動画、ZIPはローカルに保管します。

再生成は[共通レンダラーと手順](https://github.com/enikumaah1988/muos-rg35xxh-personal-config/blob/implementation-preparation/docs/preview-guide.md)を使用し、`--mono` にローカル候補パッケージを渡します。起動PNGと該当JSONを使い、専用素材のない充電画面はAndromedaの起動BMP流用経路として描画しています。実機での表示とブート領域への書き込みは未検証です。
