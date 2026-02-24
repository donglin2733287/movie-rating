#引入函式庫
import os
import json
from dotenv import load_dotenv
from pydantic import ValidationError

import google.generativeai as genai
from google.generativeai.types import HarmCategory, HarmBlockThreshold

from model import ReviewScores

##參數定義--start--
max_retries=3 #最大重試次數
retry_massage_list=["JSON 解析或驗證錯誤","發生預期外的錯誤"]
##參數定義--end--

#load .env get gemini api key
load_dotenv()

#set gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel(model_name="gemini-3-flash-preview")

 
def error_massage(error_type:int,e: Exception,attempt:int):
	global max_retries,retry_massage_list
	
	if attempt<max_retries:
		massage=f"第:{attempt + 1}次 {retry_massage_list[error_type]}：{e}"
	else:
		massage=f"已達最大重試次數，仍然失敗。"
	
	return massage
     

#ai評分
def ai_score(comment: str):
	global max_retries
	for attempt in range(max_retries):
		try:
			prompt = [f"任務：請仔細閱讀並分析以下使用者評論。",
					  f"目標：針對評論中明確提及的「劇情」(story_score)、「演技」(acting_score)、「視覺」(visuals_score)、「音樂」(music_score)、「整體」(overall_rating) 這五個面向進行評分。",
					  f"評分標準：對於每個面向，如果評論中有明確的正面或負面評價或者沒有提到，請給予一個介於0~5之間的整數作為評分。5代表非常好，1代表非常差，0代表沒有提到。",
					  f"解釋 (explanation)：請提供一段繁體中文文字解釋，說明如何判斷出各項評分。",
					  f"輸出格式要求：輸出必須是單一的 JSON 物件。",
					  f"評論內容如下：'{comment}'"]

			response = model.generate_content(prompt,
						safety_settings={
							HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_NONE,
							HarmCategory.HARM_CATEGORY_HARASSMENT: HarmBlockThreshold.BLOCK_NONE,
							HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_NONE,
							HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_NONE
						},
						generation_config={
							'response_mime_type': 'application/json',
							'response_schema': ReviewScores, # 指定 Pydantic 模型作為 schema
						})
			result = response.text
			itemScoreList = json.loads(result)

			#檢查回傳格式
			review_data = ReviewScores.model_validate(itemScoreList)
			# print('review_data:',review_data)
			return {'flag':True,'review_data':review_data}
			
		except (json.JSONDecodeError, ValidationError) as e: # 捕獲 JSON 解析錯誤和 Pydantic 驗證錯誤
			error_massage(0,e,attempt)

		except Exception as e: # 捕獲其他潛在的 API 錯誤或網路問題
			error_massage(1,e,attempt)

	return {'flag':False}
#--end def ai_score--
