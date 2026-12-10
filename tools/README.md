# tools（口上・ERB汎用チェックスクリプト）

現役で使用する汎用検証スクリプトとキャラ仕様定義のみを置いています。
（過去の一時スクリプト・バックアップ・作業ログ類はすべて `../開発・監査ログ_作業スクリプト/過去作業アーカイブ_20261126/` に集約済みです）

## スクリプト一覧
- `check_clothing_commentary.py` — 着衣系コマンドの状況説明セリフ（「服の上から〜」等）の検出
- `check_perspective_reversal.py` — 使役系コマンドの主客・視点逆転の検出
- `audit_koujo_integrity.py` — 口上構造・注釈・コマンド視点契約・仕様表の整合監査
  - 定義ファイル：`koujo_integrity_contracts.json`、`koujo_manifest.json`、`koujo_specs/`
