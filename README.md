# ToDoリスト（Streamlit Web版）

DB02・4グループ（T25D0018）の課題用 ToDoリスト Webアプリです。  
機能設計シート（C03）と UI デザイン案（`UI.png`）をもとに作成しています。

## 主な機能

- **Must機能**
  - タスクを追加できる（追加後は入力欄を自動でクリア）
  - タスクの完了／未完了をチェックボックスで切り替えられる
  - タスクを削除できる
- **Want機能**
  - 「すべて」「未完了」「完了済み」でタスクを絞り込める
  - 完了した割合を進捗バーとパーセンテージ（%）で表示できる

## 起動方法（Windows PowerShell）

```powershell
# 仮想環境を有効化
.\.venv\Scripts\Activate.ps1

# Streamlit Webアプリを起動
streamlit run app.py
```

ブラウザで `http://localhost:8501` が開きます。
