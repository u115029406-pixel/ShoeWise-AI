
import os
from google import genai


MODEL_NAME = "gemini-3.8-flash"


def recommend_shoes(foot_analysis, user_requirements):
    """
    ShoeWise AI 個人化鞋款推薦引擎

    foot_analysis:
        Gemini 足部照片分析結果

    user_requirements:
        使用者的鞋款需求
    """

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "找不到 GEMINI_API_KEY，請檢查環境變數設定。"
        )

    client = genai.Client(api_key=api_key)

    prompt = f"""
你是 ShoeWise AI 的專業個人化鞋款推薦助理。

你的工作是根據使用者提供的足部照片分析結果及個人需求，
提出具有實用性、合理性及清楚理由的鞋款推薦。

【足部照片分析結果】
{foot_analysis}

【使用者需求】
{user_requirements}

請遵守以下推薦原則：

一、需求優先
- 優先符合使用者指定的鞋款類型。
- 優先考慮主要穿著情境。
- 必須考慮使用者的預算。
- 必須考慮使用者自述的腳掌寬度。
- 必須考慮其他個人需求。
- 不可以只根據足部照片決定鞋款。

二、足部分析限制
- 不可以根據普通照片宣稱精確測量腳長或腳寬。
- 不可以診斷扁平足或其他疾病。
- 不可以把無法確認的特徵當成事實。
- 如果資料不足，請明確說明。

三、推薦三個級距

【基本款】
以經濟實用為主要方向，符合使用者主要需求。

【中階款】
兼顧舒適度、性能與價格。

【高階款】
提供較進階的功能，但必須說明額外價值。

四、商品真實性
- 不可以捏造品牌、鞋款型號、價格或商品連結。
- 如果沒有可靠商品資料，請明確標示「尚未查證」。
- 不得把推測價格寫成已確認的市場價格。
- 不得虛構商品規格。

五、每個級距請提供：

1. 推薦方向
2. 品牌與鞋款型號（無法確認時請標示待查證）
3. 參考價格（無法確認時標示待查證）
4. 主要功能與特色
5. 適合使用者的原因
6. 優點
7. 缺點
8. 試穿及尺寸注意事項

六、最後提供：
- 三款推薦的差異比較。
- 最推薦的選擇及理由。
- 使用者還需要確認的資訊。

請使用繁體中文。
請以清楚的標題及條列方式呈現。
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if not response.text:
        raise ValueError(
            "Gemini 沒有產生有效的鞋款推薦內容。"
        )

    return response.text
