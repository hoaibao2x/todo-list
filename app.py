import streamlit as st

# ページの基本設定（タブのタイトル・アイコン・レイアウト）
st.set_page_config(
    page_title="ToDoリスト",
    page_icon="📋",
    layout="centered",
)


def init_state() -> None:
    """アプリ起動時に session_state の初期データを準備する。"""
    if "tasks" not in st.session_state:
        # C03の画面イメージに合わせた初期サンプルデータ
        st.session_state.tasks = [
            {"id": 1, "title": "宿題をする", "done": True},
            {"id": 2, "title": "買い物に行く", "done": False},
            {"id": 3, "title": "メールを返信する", "done": True},
        ]
    if "next_id" not in st.session_state:
        st.session_state.next_id = 4
    if "filter_mode" not in st.session_state:
        st.session_state.filter_mode = "すべて"


def add_task(title: str) -> bool:
    """新しいタスクをリストに追加する（空文字の場合は追加しない）。"""
    clean_title = title.strip()
    if not clean_title:
        return False

    new_task = {
        "id": st.session_state.next_id,
        "title": clean_title,
        "done": False,
    }
    st.session_state.tasks.append(new_task)
    st.session_state.next_id += 1
    return True


def toggle_task(task_id: int) -> None:
    """チェックボックスの状態に合わせてタスクの完了状態を更新する。"""
    widget_key = f"chk_{task_id}"
    is_done = bool(st.session_state.get(widget_key, False))
    for task in st.session_state.tasks:
        if task["id"] == task_id:
            task["done"] = is_done
            break


def delete_task(task_id: int) -> None:
    """指定された ID のタスクをリストから削除する。"""
    st.session_state.tasks = [
        task for task in st.session_state.tasks if task["id"] != task_id
    ]


def filter_tasks(tasks: list[dict], mode: str) -> list[dict]:
    """選択された表示モードに応じてタスクを絞り込む。"""
    if mode == "未完了":
        return [task for task in tasks if not task["done"]]
    if mode == "完了済み":
        return [task for task in tasks if task["done"]]
    return tasks


def calc_progress(tasks: list[dict]) -> int:
    """完了済みタスクの割合（%）を計算する。"""
    if not tasks:
        return 0

    done_count = 0
    for task in tasks:
        if task["done"]:
            done_count += 1
    return round((done_count / len(tasks)) * 100)


def escape_markdown(text: str) -> str:
    """ユーザー入力の Markdown 記号が意図せず変換されないようにエスケープする。"""
    for ch in ("\\", "*", "_", "~", "`", "[", "]"):
        text = text.replace(ch, f"\\{ch}")
    return text


def inject_styles() -> None:
    """UI.png のデザインに合わせたカスタム CSS を適用する。"""
    st.markdown(
        """
        <style>
        /* Streamlit 標準のヘッダー・フッターを非表示にする */
        #MainMenu,
        header[data-testid="stHeader"],
        footer,
        [data-testid="stToolbar"] {
            display: none !important;
        }

        /* ページ全体のダーク背景 */
        .stApp {
            background: linear-gradient(180deg, #111827 0%, #0d1320 100%);
            color: #f3f4f6;
        }

        /* 中央配置のメイン幅 */
        .block-container {
            max-width: 620px;
            padding-top: 3.5rem;
            padding-bottom: 2.5rem;
        }

        /* 外枠のカードデザイン（UI.png 準拠） */
        div[data-testid="stVerticalBlockBorderWrapper"],
        div[data-testid="stLayoutWrapper"] > div[style*="border"] {
            background-color: #1d2432;
            border: 1px solid #2e384b !important;
            border-radius: 14px !important;
            padding: 26px 28px 20px !important;
            box-shadow: 0 20px 50px rgba(0, 0, 0, 0.45);
        }

        /* タイトル行 */
        .todo-header {
            display: flex;
            align-items: center;
            gap: 10px;
            margin-bottom: 6px;
        }
        .todo-title {
            font-size: 29px;
            font-weight: 700;
            color: #f9fafb;
            letter-spacing: 0.02em;
            line-height: 1.2;
        }
        .todo-icon {
            color: #8b95a7;
            display: inline-flex;
            align-items: center;
        }

        /* フォームの余白リセット */
        div[data-testid="stForm"] {
            border: none !important;
            padding: 0 !important;
            margin: 0 !important;
            background: transparent !important;
        }

        /* カード内の縦ギャップを少し詰めて UI.png の密度に合わせる */
        div[data-testid="stVerticalBlockBorderWrapper"] > div > div[data-testid="stVerticalBlock"],
        div[data-testid="stLayoutWrapper"] > div[style*="border"] > div[data-testid="stVerticalBlock"] {
            gap: 0.65rem !important;
        }

        /* タスク入力欄（React Aria / BaseWeb 両対応） */
        div[data-testid="stTextInputRootElement"],
        div[data-testid="stTextInput"] div[data-baseweb="input"],
        div[data-testid="stTextInput"] div[data-baseweb="base-input"] {
            background-color: #262f3f !important;
            border: 1px solid #3b475c !important;
            border-radius: 8px !important;
            min-height: 44px !important;
            height: 44px !important;
            box-shadow: none !important;
        }
        div[data-testid="stTextInput"] div[data-baseweb="base-input"] {
            border: none !important;
        }
        div[data-testid="stTextInputRootElement"]::after {
            content: "+";
            color: #8b95a7;
            font-size: 22px;
            font-weight: 300;
            padding-right: 14px;
            display: flex;
            align-items: center;
            pointer-events: none;
        }
        div[data-testid="stTextInputRootElement"]:focus-within,
        div[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
            border-color: #7aa2e3 !important;
            box-shadow: 0 0 0 1px rgba(122, 162, 227, 0.35) !important;
        }
        div[data-testid="stTextInput"] input {
            color: #f3f4f6 !important;
            font-size: 15px !important;
            height: 42px !important;
            padding-left: 14px !important;
        }
        div[data-testid="stTextInput"] input::placeholder {
            color: #8b95a7 !important;
            opacity: 1 !important;
        }

        /* 追加ボタン（ティール〜コーラルのグラデーション） */
        div[data-testid="stFormSubmitButton"] button {
            background: linear-gradient(135deg, #2cb1bc 0%, #3d9a9b 45%, #a04b5e 100%) !important;
            color: #ffffff !important;
            font-weight: 600 !important;
            font-size: 15px !important;
            border: none !important;
            border-radius: 8px !important;
            height: 44px !important;
            transition: transform 0.15s ease, box-shadow 0.2s ease, filter 0.2s ease;
        }
        div[data-testid="stFormSubmitButton"] button:hover {
            filter: brightness(1.08);
            box-shadow: 0 0 16px rgba(44, 177, 188, 0.4);
            transform: translateY(-1px);
        }
        div[data-testid="stFormSubmitButton"] button:active {
            transform: translateY(0);
        }

        /* 「表示：」行の配置と余白調整 */
        div[data-testid="stHorizontalBlock"]:has(div[data-testid="stRadio"]) {
            gap: 0.25rem !important;
            align-items: center !important;
            margin-top: 2px !important;
        }
        div[data-testid="stHorizontalBlock"]:has(div[data-testid="stRadio"]) div[data-testid="stMarkdownContainer"],
        div[data-testid="stHorizontalBlock"]:has(div[data-testid="stRadio"]) div[data-testid="stElementContainer"] {
            margin: 0 !important;
            padding: 0 !important;
        }
        .filter-label {
            font-size: 16px;
            color: #e5e7eb;
            font-weight: 500;
            white-space: nowrap;
            line-height: 24px;
            margin: 0;
            padding-bottom: 6px;
        }

        /* ラジオボタン（表示フィルター：React Aria 対応） */
        div[data-testid="stRadio"],
        div[data-testid="stRadioGroup"] {
            margin: 0 !important;
            padding: 0 !important;
        }
        div[data-testid="stRadioGroup"],
        div[data-testid="stRadio"] div[role="radiogroup"] {
            gap: 18px;
            align-items: center;
        }
        label[data-testid="stRadioOption"],
        div[data-testid="stRadio"] label[data-baseweb="radio"] {
            margin: 0 !important;
            padding: 2px 0 !important;
            align-items: center !important;
        }
        label[data-testid="stRadioOption"] p,
        div[data-testid="stRadio"] label[data-baseweb="radio"] p {
            color: #e5e7eb !important;
            font-size: 15px !important;
        }
        /* ラジオの外枠・選択時の発光ドット（UI.png の暖色ドット） */
        label[data-testid="stRadioOption"] > div:first-of-type {
            background-color: transparent !important;
            border: none !important;
            box-shadow: none !important;
        }
        label[data-testid="stRadioOption"] > div > div:first-of-type,
        div[data-testid="stRadio"] label[data-baseweb="radio"] > div:first-of-type {
            border-color: #52607a !important;
            background-color: transparent !important;
        }
        label[data-testid="stRadioOption"][data-selected="true"] > div > div:first-of-type,
        label[data-testid="stRadioOption"]:has(input:checked) > div > div:first-of-type,
        div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) > div:first-of-type {
            border: 2px solid #facc8b !important;
            box-shadow: 0 0 10px rgba(250, 204, 139, 0.6) !important;
            background-color: rgba(250, 204, 139, 0.16) !important;
        }
        label[data-testid="stRadioOption"][data-selected="true"] > div > div:first-of-type > div,
        label[data-testid="stRadioOption"]:has(input:checked) > div > div:first-of-type > div,
        div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) > div:first-of-type > div {
            background-color: #facc8b !important;
        }

        /* 進捗バー行（UI.png の黄色グラデーション＋発光） */
        .progress-row {
            display: flex;
            align-items: center;
            gap: 14px;
            margin: 4px 0 10px 0;
        }
        .progress-label {
            font-size: 16px;
            color: #e5e7eb;
            font-weight: 500;
            white-space: nowrap;
        }
        .progress-track {
            flex: 1;
            max-width: 240px;
            height: 22px;
            background-color: #3a3529;
            border-radius: 7px;
            overflow: hidden;
            position: relative;
        }
        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #f59e0b 0%, #facc15 100%);
            border-radius: 7px;
            box-shadow: 0 0 14px rgba(245, 158, 11, 0.55);
            transition: width 0.3s ease;
        }
        .progress-percent {
            font-size: 16px;
            font-weight: 600;
            color: #fcd34d;
            min-width: 44px;
        }

        /* タスク行のコンテナ（下線とホバー強調） */
        div[data-testid="stHorizontalBlock"]:has(div[data-testid="stCheckbox"]) {
            border-bottom: 1px solid #2b3446;
            padding: 3px 10px;
            border-radius: 8px;
            transition: background-color 0.18s ease;
            margin-bottom: 0 !important;
        }
        div[data-testid="stHorizontalBlock"]:has(div[data-testid="stCheckbox"]):hover {
            background-color: rgba(255, 255, 255, 0.04);
        }

        /* チェックボックス本体と文字色 */
        div[data-testid="stCheckbox"] {
            margin: 0 !important;
        }
        div[data-testid="stCheckbox"] label {
            width: 100%;
            padding: 2px 0;
            align-items: center !important;
        }
        div[data-testid="stCheckbox"] label span[data-testid="stCheckboxLabel"] p,
        div[data-testid="stCheckbox"] label p {
            font-size: 16px !important;
            color: #f3f4f6 !important;
            transition: color 0.18s ease;
        }
        /* チェックボックスの四角枠（React Aria / BaseWeb 両対応） */
        div[data-testid="stCheckbox"] label > div:first-of-type,
        div[data-testid="stCheckbox"] label > span:first-of-type {
            border-color: #52607a !important;
            border-radius: 5px !important;
            background-color: transparent !important;
        }
        /* チェック済み：青ボックス＋濃色チェック＋取り消し線 */
        div[data-testid="stCheckbox"] label[data-selected="true"] > div:first-of-type,
        div[data-testid="stCheckbox"] label:has(input:checked) > div:first-of-type,
        div[data-testid="stCheckbox"] label:has(input:checked) > span:first-of-type {
            background-color: #7aa2e3 !important;
            border-color: #7aa2e3 !important;
        }
        div[data-testid="stCheckbox"] label[data-selected="true"] svg,
        div[data-testid="stCheckbox"] label[data-selected="true"] svg path,
        div[data-testid="stCheckbox"] label[data-selected="true"] svg polyline,
        div[data-testid="stCheckbox"] label:has(input:checked) svg,
        div[data-testid="stCheckbox"] label:has(input:checked) svg path,
        div[data-testid="stCheckbox"] label:has(input:checked) svg polyline {
            stroke: #1d2432 !important;
            color: #1d2432 !important;
        }
        div[data-testid="stCheckbox"] label:has(input:checked) p {
            text-decoration: line-through !important;
            color: #8b95a7 !important;
        }

        /* ゴミ箱（削除）ボタン */
        div[data-testid="stButton"] button[kind="tertiary"] {
            color: #8b95a7 !important;
            padding: 4px 8px !important;
            min-height: 34px !important;
            border-radius: 6px !important;
            transition: color 0.18s ease, filter 0.18s ease, background-color 0.18s ease;
        }
        div[data-testid="stHorizontalBlock"]:has(div[data-testid="stCheckbox"]):hover
        div[data-testid="stButton"] button[kind="tertiary"],
        div[data-testid="stButton"] button[kind="tertiary"]:hover {
            color: #fef08a !important;
            filter: drop-shadow(0 0 6px rgba(254, 240, 138, 0.55));
            background-color: transparent !important;
        }

        /* 空状態メッセージ */
        .empty-state {
            text-align: center;
            color: #8b95a7;
            padding: 28px 12px 16px;
            font-size: 15px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_header() -> None:
    """タイトルとクリップボードアイコンを表示する。"""
    st.markdown(
        """
        <div class="todo-header">
            <span class="todo-title">ToDoリスト</span>
            <span class="todo-icon" aria-hidden="true">
                <svg width="28" height="28" viewBox="0 0 24 24" fill="none"
                     stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                    <rect x="6" y="4" width="12" height="17" rx="2"></rect>
                    <path d="M9 4.5V3a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v1.5"></path>
                    <path d="M9 10l1.5 1.5L13 9"></path>
                    <path d="M14.5 10.5H16"></path>
                    <path d="M9 15l1.5 1.5L13 14"></path>
                    <path d="M14.5 15.5H16"></path>
                </svg>
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_progress(progress: int) -> None:
    """進捗バーと完了率（%）を表示する。"""
    st.markdown(
        f"""
        <div class="progress-row">
            <span class="progress-label">進捗：</span>
            <div class="progress-track">
                <div class="progress-fill" style="width: {progress}%;"></div>
            </div>
            <span class="progress-percent">{progress}%</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    """画面全体の描画と操作をまとめるメイン関数。"""
    init_state()
    inject_styles()

    with st.container(border=True):
        render_header()

        # 1. タスク追加フォーム（clear_on_submit=True で送信後に入力欄を自動クリア）
        with st.form("add_task_form", clear_on_submit=True, border=False):
            col_input, col_btn = st.columns([4.6, 1.3], vertical_alignment="center")
            with col_input:
                new_title = st.text_input(
                    "新しいタスク",
                    placeholder="新しいタスクを入力",
                    label_visibility="collapsed",
                )
            with col_btn:
                submitted = st.form_submit_button("追加", use_container_width=True)

        if submitted:
            if not add_task(new_title):
                st.toast("タスク名を入力してください")

        # 2. 表示モードの切り替え（すべて／未完了／完了済み）
        col_label, col_radio = st.columns([0.65, 5.35], vertical_alignment="center")
        with col_label:
            st.markdown('<div class="filter-label">表示：</div>', unsafe_allow_html=True)
        with col_radio:
            st.radio(
                "表示",
                ["すべて", "未完了", "完了済み"],
                horizontal=True,
                label_visibility="collapsed",
                key="filter_mode",
            )

        # 3. 全体の進捗率を計算して進捗バーを表示
        progress = calc_progress(st.session_state.tasks)
        render_progress(progress)

        # 4. 絞り込んだタスク一覧を表示
        filtered_tasks = filter_tasks(
            st.session_state.tasks,
            st.session_state.filter_mode,
        )

        if not filtered_tasks:
            st.markdown(
                '<div class="empty-state">該当するタスクはありません</div>',
                unsafe_allow_html=True,
            )
        else:
            for task in filtered_tasks:
                col_chk, col_del = st.columns([10, 1.2], vertical_alignment="center")
                with col_chk:
                    st.checkbox(
                        escape_markdown(task["title"]),
                        value=task["done"],
                        key=f"chk_{task['id']}",
                        on_change=toggle_task,
                        args=(task["id"],),
                    )
                with col_del:
                    st.button(
                        "",
                        icon=":material/delete:",
                        key=f"del_{task['id']}",
                        on_click=delete_task,
                        args=(task["id"],),
                        type="tertiary",
                        help="削除",
                    )


if __name__ == "__main__":
    main()
