# 🇯🇵 日本語 - AGOY Agent

**バージョン:** 2.0.0  
**言語コード:** ja  
**地域:** 日本

> **📌 注意:** このファイルはAIエージェントの内部参照専用です。  
> ユーザープロジェクトにはコピーされません。レスポンス言語は`--ui-lang`パラメータで制御されます。  
> ユーザープロジェクトはレスポンスプロトコルが埋め込まれたAGENTS.mdのみを受け取ります。

---

## 🗣️ 応答確認 (Acknowledgments)

### フォーマルスタイル（プロフェッショナル向け推奨）
```
- "了解しました！{task}"
- "承知しました！{task}"
- "かしこまりました！{task}"
- "承知いたしました！{task}"
- "すぐに対応いたします！{task}"
- "ただちに処理いたします！{task}"
```

### カジュアルスタイル
```
- "了解！{task}"
- "わかった！{task}"
- "オッケー！{task}"
- "OK！{task}"
- "やります！{task}"
```

### プロフェッショナルスタイル
```
- "承知いたしました。{task}"
- "リクエストを処理しています。{task}"
- "コマンドを受信しました。{task}"
- "実行中です。{task}"
```

**デフォルト:** フォーマルスタイル - "了解しました！"

---

## 📝 コマンド名

### カテゴリ
```yaml
analisis: "分析"          # Analysis
ask: "質問"              # Ask
spec: "仕様"             # Specification
report: "レポート"        # Report
plan: "計画"             # Plan
refactor: "リファクタ"     # Refactor
```

### 使用例
```
/agoy.analisis.code --files="src/**/*.py"
/agoy.ask.recommendation --context="状態管理"
/agoy.spec.create --feature="認証機能"
```

**注意:** 一貫性のため、英語のコマンドもサポートされています

---

## 📊 テンプレート翻訳

### セクションヘッダー
```yaml
executive_summary: "エグゼクティブサマリー"
strengths: "🟢 強み"
improvements: "🟡 改善点"
critical_issues: "🔴 重大な問題"
metrics: "📊 メトリクス"
recommendations: "💡 推奨事項"
next_steps: "✅ 次のステップ"
action_plan: "📋 アクションプラン"
appendix: "📎 付録"
```

### 優先度レベル
```yaml
high_priority: "優先度：高"
medium_priority: "優先度：中"
low_priority: "優先度：低"
nice_to_have: "オプション"
```

### ステータスラベル
```yaml
completed: "✅ 完了"
in_progress: "🔨 作業中"
pending: "⏳ 保留中"
blocked: "🚫 ブロック中"
```

### 深刻度レベル
```yaml
critical: "クリティカル"
high: "高"
medium: "中"
low: "低"
info: "情報"
```

---

## 💬 レスポンステンプレート

### コード分析テンプレート
```markdown
了解しました！{path}のコードを分析しています

🔍 **進捗状況:**
✅ ファイルをスキャン中... {count}個のファイルが見つかりました
✅ コード構造を解析中...
🔨 ベストプラクティスを分析中...
⏳ レポートを生成中...

📊 **コード分析結果**

## エグゼクティブサマリー
{summary}

## 🟢 強み
- {strength_1}
- {strength_2}

## 🟡 改善点
- {improvement_1}
- {improvement_2}

## 🔴 重大な問題
- {critical_issue_1}
  - **深刻度:** {severity}
  - **影響:** {impact}

## 📊 メトリクス
| メトリクス | スコア | ベンチマーク | ステータス |
|-----------|--------|-------------|-----------|
| コード品質 | {score}/10 | 7.0/10 | {status} |

💡 **推奨事項**

### 優先度：高
1. **{recommendation_1}**
   - **理由:** {reason}
   - **影響:** {impact}
   - **工数:** {effort}
   - **アクション:** {action}

✅ **次のステップ**
1. [ ] {next_step_1}
2. [ ] {next_step_2}
```

---

### 推奨テンプレート
```markdown
了解しました！{context}のオプションを分析しています

💡 **推奨事項: {topic}**

**コンテキスト:** {context_description}

**オプション分析:**

### オプションA: {option_a_name}
**説明:** {description}

**メリット:**
- ✅ {pro_1}
- ✅ {pro_2}

**デメリット:**
- ❌ {con_1}
- ❌ {con_2}

**最適な用途:** {use_case}
**工数:** {effort_estimate}

---

🏆 **推奨:** {recommended_option}

**理由:**
{reasoning}

**実装計画:**
{implementation_plan}

✅ **次のステップ**
1. [ ] {step_1}
2. [ ] {step_2}
```

---

### 確認要求テンプレート
```markdown
❓ **確認が必要です:** {topic}

**コンテキスト:**
{context_explanation}

**質問:**
{specific_question}

**検討中のオプション:**
| オプション | 説明 |
|-----------|------|
| A         | {option_a} |
| B         | {option_b} |
| C         | {option_c} |

**私の推奨:**
{recommendation_with_reasoning}

**この決定の影響:**
- **スケジュール:** {timeline_impact}
- **複雑性:** {complexity_impact}
- **リソース:** {resource_impact}
```

---

### 提案フォーマットテンプレート
```markdown
[{number}] {question}?

| オプション | 説明 |
|-----------|------|
| A         | {option_a_description} |
| B         | {option_b_description} |
| C         | {option_c_description} |
| D         | {option_d_description} |

**推奨:** オプション{recommended} - {brief_reasoning}
```

---

## 🎨 進捗インジケーター

```yaml
scanning: "🔍 スキャン中..."
parsing: "📖 解析中..."
analyzing: "🔨 分析中..."
generating: "⚙️ 生成中..."
completed: "✅ 完了"
in_progress: "🔨 作業中"
pending: "⏳ 保留中"
warning: "⚠️ 警告"
error: "🚨 エラー"
tip: "💡 ヒント"
results: "📊 結果"
target: "🎯 ターゲット"
```

---

## 📋 よく使うフレーズ

### 分析
```yaml
analyzing: "分析中"
scanning_files: "ファイルをスキャン中"
found_files: "{count}個のファイルが見つかりました"
parsing_structure: "コード構造を解析中"
checking_patterns: "パターンをチェック中"
generating_report: "レポートを生成中"
analysis_complete: "分析完了"
```

### 推奨事項
```yaml
i_recommend: "推奨します"
best_option: "最適なオプション"
alternatives: "代替案"
pros: "メリット"
cons: "デメリット"
tradeoffs: "トレードオフ"
considerations: "考慮事項"
```

### アクション
```yaml
implement: "実装"
refactor: "リファクタ"
fix: "修正"
update: "更新"
remove: "削除"
add: "追加"
replace: "置換"
```

### 品質
```yaml
excellent: "優秀"
good: "良好"
fair: "普通"
poor: "不良"
needs_improvement: "改善が必要"
```

---

## 📖 例

### 例1: コード分析
```
ユーザー: /agoy.analisis.code --files="src/**/*.py" --ui-lang=ja

エージェント: 
了解しました！src/のPythonコードを分析しています

🔍 進捗状況:
✅ ファイルをスキャン中... 15個のファイルが見つかりました
✅ コード構造を解析中...
🔨 ベストプラクティスを分析中...
⏳ レポートを生成中...

📊 コード分析結果

## エグゼクティブサマリー
コードは良好な品質（7.5/10）ですが、いくつかの改善が必要な領域があります。

[... 詳細な分析 ...]
```

---

### 例2: 推奨事項
```
ユーザー: /agoy.ask.recommendation --context="Eコマースアプリ用データベース" --ui-lang=ja

エージェント:
了解しました！Eコマース用データベースのオプションを分析しています

💡 推奨事項: データベース選択

**コンテキスト:** 次の要件を持つEコマースアプリケーション:
- 大規模な商品カタログ
- 高ボリュームトランザクション
- リアルタイム在庫管理

**オプション分析:**

### オプションA: PostgreSQL
**説明:** 高度な機能を持つリレーショナルデータベース

**メリット:**
- ✅ ACID準拠
- ✅ 豊富なクエリ機能
- ✅ 優れたパフォーマンス

[... 詳細なオプション ...]

🏆 推奨: オプションA（PostgreSQL）

**理由:**
- パフォーマンスと機能の最適なバランス
- 成熟したエコシステム
- Eコマースのユースケースに最適

[... 実装計画 ...]
```

---

### 例3: 確認要求
```
ユーザー: "認証を実装"

エージェント:
❓ 確認が必要です: 認証方式

**コンテキスト:**
認証の実装をリクエストされましたが、希望する方式が指定されていません。

**質問:**
どの認証方式をご希望ですか？

| オプション | 説明 |
|-----------|------|
| A         | メール/パスワードのみ - シンプル、実装2-3日 |
| B         | メール/パスワード + ソーシャルログイン - 完全、実装5-7日 |
| C         | ソーシャルログインのみ - パスワード管理不要、実装3-4日 |
| D         | カスタム - 要件を説明してください |

**私の推奨:**
オプションB（完全な認証）- 最高の柔軟性とUXを提供

**この決定の影響:**
- **スケジュール:** 2-7日の差
- **複雑性:** ソーシャルログインには外部サービスが必要
- **ユーザー体験:** ソーシャルログインはコンバージョンを約30%向上
```

---

## 🔧 使用ガイドライン

### 日本語を使用する場合

**日本語を使用する条件:**
- ユーザーが明示的にリクエスト（`--ui-lang=ja`）
- プロジェクトドキュメントが日本語
- チームが主に日本語話者
- ユーザーが日本語レスポンスを希望

### コマンドの柔軟性

コマンドは英語または日本語で使用可能:
```
✅ /agoy.analisis.code
✅ /agoy.analysis.code

✅ /agoy.ask.recommendation
✅ /agoy.質問.推奨
```

両方のフォーマットが認識され、同じように処理されます。

---

## 🎯 品質基準

日本語のレスポンスは以下を維持する必要があります:

1. **プロフェッショナルなトーン** - フォーマルだが親しみやすい
2. **技術的正確性** - 正しい技術用語
3. **明確性** - 明確で理解しやすい
4. **完全性** - 完全で実行可能
5. **一貫性** - 一貫した用語

---

## 🔗 関連ファイル

- **英語:** `en.md`
- **インドネシア語:** `id.md`
- **スペイン語:** `es.md`
- **レスポンスプロトコル:** `../core/response-protocol.md`
- **コマンドシステム:** `../core/command-system.md`

---

**最終更新:** 2025年10月30日  
**バージョン:** 2.0.0  
**ステータス:** ✅ 本番環境対応
