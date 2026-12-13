
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from recommendation import recommend_shoes

# 載入本機環境變數
load_dotenv()

# 網頁基本設定
st.set_page_config(
    page_title="ShoeWise AI",
    page_icon="👟",
    layout="wide"
)

# Gemini 模型設定
MODEL_NAME = "gemini-3.8-flash"



def analyze_foot_image(images, user_requirements):
    """使用 Gemini 分析多張足部照片"""

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("找不到 GEMINI_API_KEY，請檢查 .env 設定。")

    client = genai.Client(api_key=api_key)

    prompt = f"""
你是 ShoeWise AI 的足部外觀觀察助理。

請綜合使用者上傳的所有足部照片，
以繁體中文進行客觀、謹慎的外觀分析。

照片可能包含腳背俯視、足弓側面及腳底等不同角度。
請判斷每張照片實際呈現的角度，不可假設一定提供所有角度。

使用者需求：
{user_requirements}

請依照以下項目回答：

一、照片品質
- 分別說明各張照片是否清晰。
- 足部是否完整呈現？
- 是否有光線、角度或遮擋問題？

二、可觀察的足部外觀
- 描述照片中可見的足部輪廓。
- 描述可辨識的腳趾排列。
- 描述足部外觀及相對寬度的視覺特徵。
- 如果有足部內側側面照片，可描述可見的足弓輪廓。
- 無法判斷的項目請明確標示無法判斷。

三、鞋款選擇注意事項
- 根據照片中可見的外觀，提出選鞋時值得留意的地方。
- 不要推薦未經查證的商品。

四、額外提醒
- 普通照片不能精確測量腳長或腳寬。
- 不可以診斷扁平足、足弓異常或其他疾病。
- 不可以僅憑照片推斷足部健康狀況。
- 如果照片品質不足，請建議使用者重新拍攝。

請使用清楚的繁體中文，
並區分確實可見的特徵與無法確認的推測。
"""

    contents = [prompt]

    for image_bytes, mime_type in images:
        contents.append(
            types.Part.from_bytes(
                data=image_bytes,
                mime_type=mime_type
            )
        )

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents
    )

    if not response.text:
        raise ValueError("Gemini 沒有產生有效的分析文字。")

    return response.text


# =========================
# ShoeWise AI 首頁
# =========================

st.title("👟 ShoeWise AI")
st.subheader("智慧足型分析與個人化鞋款推薦")

st.write(
    "透過 AI 技術，協助你了解自己的足部外觀，"
    "並找到符合需求與生活習慣的鞋款。"
)

st.divider()

# =========================
# 第一步：上傳照片
# =========================

st.header("📸 第一步：上傳足部照片")

st.write("請上傳清晰的足部照片，作為 AI 分析參考。")


uploaded_files = st.file_uploader(
    "選擇足部照片（最多 3 張）",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=True
)

if uploaded_files:
    if len(uploaded_files) > 3:
        st.warning("最多只能上傳 3 張照片，請重新選擇。")
    else:
        st.write(f"目前已上傳 {len(uploaded_files)} 張照片")

        captions = [
            "照片 1：足部俯視角度",
            "照片 2：足部內側側面",
            "照片 3：足底角度"
        ]

        columns = st.columns(len(uploaded_files))

        for i, uploaded_file in enumerate(uploaded_files):
            with columns[i]:
                st.image(
                    uploaded_file,
                    caption=captions[i],
                    width=220
                )


st.divider()

# =========================
# 第二步：選擇鞋款需求
# =========================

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

# =========================
# 第三步：Gemini AI 分析
# =========================

st.header("✨ 第三步：開始 ShoeWise AI 分析")



if st.button("開始 ShoeWise AI 分析", type="primary"):

    if not uploaded_files:
        st.warning("請先上傳至少一張足部照片，才能進行圖片分析。")

    elif len(uploaded_files) > 3:
        st.warning("最多只能上傳 3 張照片，請重新選擇。")

    else:
        requirements = f"""
        鞋款類型：{shoe_type}
        穿著情境：{purpose}
        主要需求：{foot_feeling}
        預算：{budget}
        自述腳掌寬度：{foot_width}
        其他需求：{extra_info if extra_info else "無"}
        """

        st.subheader("📋 你的需求摘要")

        st.write(f"**鞋款類型：** {shoe_type}")
        st.write(f"**穿著情境：** {purpose}")
        st.write(f"**主要需求：** {foot_feeling}")
        st.write(f"**預算：** {budget}")
        st.write(f"**腳掌寬度：** {foot_width}")

        if extra_info:
            st.write(f"**其他需求：** {extra_info}")

        st.divider()

        st.subheader("🤖 Gemini AI 足部照片分析")

        try:
            images = [
                (uploaded_file.getvalue(), uploaded_file.type)
                for uploaded_file in uploaded_files
            ]

            with st.spinner("Gemini 正在分析你的足部照片，請稍候..."):

                result = analyze_foot_image(
                    images,
                    requirements
                )

            st.success("Gemini 圖片分析完成！")

            st.subheader("📋 Gemini 足部照片分析結果")
            st.markdown(result)

            st.divider()

            st.subheader("👟 ShoeWise AI 個人化鞋款推薦")

            with st.spinner("AI 正在整合你的需求並推薦適合的鞋款..."):

                recommendation = recommend_shoes(
                    foot_analysis=result,
                    user_requirements=requirements
                )

            st.success("個人化鞋款推薦完成！")
            st.markdown(recommendation)

        except Exception as e:
            st.error("AI 分析發生錯誤，請檢查設定或稍後重試。")
            st.code(f"{type(e).__name__}: {e}")

        st.info(
            "提醒：本系統僅提供照片外觀觀察，"
            "不具備醫療診斷或精確足部測量功能。"
        )


st.divider()

st.caption(
    "ShoeWise AI | Intelligent Foot Analysis & Shoe Recommendation"
)
