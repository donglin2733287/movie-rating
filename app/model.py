from pydantic import BaseModel, Field

class ReviewScores(BaseModel):
    story_score: int = Field(description="劇情評分，應為整數0~5，若未提及評分為0。")
    acting_score: int = Field(description="演員演技評分，應為整數0~5，若未提及評分為0。")
    visuals_score: int = Field(description="畫面、場景評分，應為整數0~5，若未提及評分為0。")
    music_score: int = Field(description="音樂、音效評分，應為整數0~5，若未提及評分為0。")
    overall_rating: int = Field(description="整體評分，應為整數0~5，若未提及評分為0。")
    explanation: str = Field(description="對各項評分如何得出，以及總體評分計算過程的詳細文字解釋。")