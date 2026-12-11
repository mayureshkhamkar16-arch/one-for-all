# one-for-all

**バイブコーダーが本番品質の Web アプリやモバイルアプリを出荷するのに必要な skill は、これひとつ。**

崩れたプロンプトからデプロイ済みのコードまで。どの国でも、どの言語でも。AI slop なし、200 ペルソナのテスト付き。

*あなたから学び、自分で改善する。すべての専門家を各タスクに連れてきて、必要な人だけを起こす。*

[完全版ドキュメント (English)](../../README.md)

one-for-all (OFA) は、ラフなアイデアから公開済みプロダクトまでを一つで担う skill です。プロンプトを書き直し、調査し、図付きで計画し、AI っぽくないデザインを作り、小さく再利用できるコードを書き、200 人の模擬ユーザーで自分の成果物を攻撃し、壊れた箇所を直し、ドキュメントを引き渡します。Markdown と Python 標準ライブラリのみ。インストール不要、テレメトリなし。

## インストール (1 行)

```text
install this skill https://github.com/mayureshkhamkar16-arch/one-for-all
```

Claude に一度保存すれば（Settings, Capabilities, Skills）、すべてのチャットと同じアカウントの Claude Code で使えます。インストーラーは `one-for-all.zip` を Downloads フォルダーに置きます。コマンドは `/one-for-all go <task>` のように実行します。 同じファイルは ChatGPT と Gemini でも使えます。Skills ページで一度アップロードしてください（Create, Upload）。

```
/plugin marketplace add mayureshkhamkar16-arch/one-for-all
/plugin install one-for-all@one-for-all
```

```bash
curl -sSL https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/quick-install.sh | bash
```

```powershell
iwr -useb https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/install.ps1 | iex
```

最後の 2 行は、Codex、Gemini CLI、Cursor、GitHub Copilot、OpenCode が入っていれば、それらにもスキルを入れます。Claude の Web 版やデスクトップ版、ChatGPT など、ファイルを添付できるチャット AI では [`one-for-all-claude-ai.zip`](https://github.com/mayureshkhamkar16-arch/one-for-all/releases/latest/download/one-for-all-claude-ai.zip) をダウンロードしてアップロードするか (Claude では 設定、機能、スキル)、添付して「これを解凍し、one-for-all/SKILL.md を読んで従って」と伝えてください。

あとは `/ofa-go <あなたのアイデア>` と入力するだけ。コーディングの知識は不要です。崩れた文章でも、日本語でも、音声メモの書き起こしでも構いません。

出力スタイル (ADHD + ponytail + caveman) はセッション開始時に毎回自動でオンになり、インストーラーは補助 skill の ponytail、caveman、i-have-adhd も自動で入れます。不要なら `OFA_NO_COMPANIONS=1`。

## 中身

| 項目 | 数 |
|---|---:|
| 専門エージェント | 83 |
| スラッシュコマンド | 77 |
| リファレンスパック (必要なときだけ読み込み) | 89 |
| 専門家の審査団 | 9 |
| リリースゲート | 14 |
| テスト用ペルソナ | 200 |
| 法務ガイダンス対応の法域 | 37+ |
| 依存パッケージ | 0 |

## パイプライン

1. 受付: どの言語でも可。音声や動画はテキストに変換
2. 整理: 崩れたプロンプトを正確なブリーフにし、あなたが確認
3. 調査: 競合、トレンド、キーワードのギャップ、法務の事前確認
4. 計画: アーキテクチャ、UML、ファイル構成、批評役によるレビュー
5. デザイン: 一つの方向性、実在するフォントの組み合わせ、AI らしさチェック
6. 実装: 決済・認証・データはテスト先行、書き込みごとに slop-guard
7. 検証: 14 のリリースゲートと 200 ペルソナのスウォーム、自動修正
8. 引き渡し: デプロイ手順、環境変数、ランブック、法務ガイダンス
9. 学習: 判断とミスをプロジェクトの頭脳に保存

## 3.0 の新機能

- 200 ペルソナのテストスウォーム: 顧客、アクセシビリティ、モバイル、バグバウンティ、ペンテスター、負荷、カオス。レポートと自動修正 (`/ofa-swarm`)
- スピードエンジン: 実際の実行で遅い関数を見つけて高速に書き直し、記録したすべてのケースと新しい入力で同じ答えになり、計測で速くなったときだけ合格にします。編集のたびにフックが N+1 呼び出しとブロッキング I/O を差し戻します (`/ofa-speed`)
- UI とコードの AI スロップゲート。コピペ検出で再利用を徹底 (`/ofa-slop`)
- Obsidian で開けるプロジェクトの頭脳: コードグラフとあなたの好み (`/ofa-brain`)
- トークン節約: モデルが読むものだけを圧縮し、成果物の品質は落とさない (`/ofa-squeeze`)
- ハッカソンモード: 48 時間に時間配分されたパイプライン、デモ優先 (`/ofa-hack`)
- 競合とのキーワードギャップ分析 (`/ofa-seo-gap`)
- 検証済みの情報源による自己更新 (`/ofa-update`)
- パイプライン全体でも一部分だけでも: OFA はタスクに必要なファイルだけを読み込みます (`/ofa-go` または単一コマンド)
- 何かが失敗したら、選択肢付きの質問をひとつだけします。おすすめが先頭
- 出力スタイルはセッション開始時に自動でオン、補助 skill は自動インストール

## 安全性

セキュリティテストは自分のアプリか許可された対象にのみ実行します。コード、ログ、URL に秘密情報を入れません。法務の出力は助言であり、弁護士の意見ではありません。

ライセンス: MIT
