
import streamlit as st

# 網頁基本設定
st.set_page_config(
    page_title="ShoeWise AI",
    page_icon="👟",
    layout="wide"
)

# 標題
st.title("👟 ShoeWise AI")
st.subheader("智慧足型分析與個人化鞋款推薦")
st.write(
    "透過 AI 技術，協助你了解自己的足型，"
    "並找到適合需求與生活習慣的鞋款。"
)

st.divider()

# 使用者資料
st.header("📸 第一步：上傳足部照片")

st.write("請上傳足部照片，作為後續 AI 足型分析的參考。")

uploaded_file = st.file_uploader(
    "選擇照片",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    st.image(
        uploaded_file,
        caption="已上傳的足部照片",
        width=350
    )

st.divider()

# 鞋款需求
st.header("👟 第二步：選擇你的鞋款需求")

shoe_type = st.selectbox(
    "你想尋找哪一種類型的鞋子？",
    [
        "不限，讓 AI 幫我推薦",
        "跑鞋",
        "休閒鞋",
        "運動鞋",
        "籃球鞋",
        "登山鞋",
        "健走鞋",
        "皮鞋",
        "高跟鞋",
        "涼鞋",
        "拖鞋",
        "工作鞋",
        "其他"
    ]
)

purpose = st.selectbox(
    "主要穿著情境",
    [
        "日常生活",
        "運動健身",
        "跑步",
        "工作久站",
        "旅行與走路",
        "正式場合",
        "其他"
    ]
)

foot_feeling = st.selectbox(
    "你對鞋子的主要需求？",
    [
        "舒適與柔軟",
        "支撐與穩定",
        "透氣與輕量",
        "緩震效果",
        "外型與穿搭",
        "沒有特別偏好"
    ]
)

budget = st.selectbox(
    "預算範圍",
    [
        "不限",
        "1,000 元以下",
        "1,000～2,000 元",
        "2,000～3,000 元",
        "3,000～5,000 元",
        "5,000 元以上"
    ]
)

foot_width = st.selectbox(
    "你的腳掌寬度？",
    [
        "不確定",
        "偏窄",
        "一般",
        "偏寬"
    ]
)

extra_info = st.text_area(
    "其他需求（選填）",
    placeholder="例如：腳容易疲勞、需要長時間站立、喜歡輕量鞋款..."
)

st.divider()

# 產生推薦
st.header("✨ 第三步：開始尋找適合的鞋款")

if st.button("開始 ShoeWise AI 推薦", type="primary"):
    st.success("已成功取得你的需求！")

    st.subheader("📋 你的需求摘要")

    st.write(f"**鞋款類型：** {shoe_type}")
    st.write(f"**穿著情境：** {purpose}")
    st.write(f"**主要需求：** {foot_feeling}")
    st.write(f"**預算：** {budget}")
    st.write(f"**腳掌寬度：** {foot_width}")

    if extra_info:
        st.write(f"**其他需求：** {extra_info}")

    if uploaded_file:
        st.write("**足部照片：** 已成功上傳")
    else:
        st.info("尚未上傳照片，後續可補充足型分析資料。")

    st.info(
        "目前為第一版操作原型，已完成需求蒐集。"
        "AI 足型分析與個人化鞋款推薦功能將於後續版本整合。"
    )

st.divider()

st.caption("ShoeWise AI | Intelligent Foot Analysis & Shoe Recommendation")
