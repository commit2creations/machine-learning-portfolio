from openai import OpenAI
import os
from src.schemas.triage_schema import FeedbackIn, FeedbackAnalysis, DetectedIssue, CustomerResponse, FeedbackBatch, DetectedIssueBatch
os.environ['OPENAI_BASE_URL'] = 'http://localhost:8080/v1'
class TriageEngine:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.client = OpenAI(base_url='http://localhost:8080', api_key=self.api_key)
        
    def llm_request(self, messages: list[dict[str, str]], response_format, model: str = "NVIDIA-Nemotron-3.5-Lightning-30B-A3B-UD-IQ4_NL.gguf", temperature: float = 0.1):
        try: 
            return self.client.chat.completions.parse(
                model=model,
                messages=messages,
                response_format=response_format,
                temperature=temperature
            )
        except Exception as e:
            print(f"Error processing request: {e}")
        return None
        
    def analyze_feedback_list(self, batch_feedback: list[FeedbackIn]) -> list[FeedbackAnalysis]:
        system_prompt = "You are a feedback analysis engine. Your task is to analyze the sentiment of the feedback and determine if an issue was detected."
        batch_size: int = 10
        response: list[FeedbackAnalysis] = []
        for i in range(0, len(batch_feedback), batch_size):
            batch = batch_feedback[i:i+batch_size]
            # batch_text = "\n".join(f"Title: {feedback.title} / Review: {feedback.review_text}" for feedback in batch)
            batch_text = "\n\n".join(f"Review ID: {feedback.review_id} \nClothing ID: {feedback.clothing_id} \nReview: {feedback.review_text}" for feedback in batch)
            batch_response = self.llm_request(
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": batch_text}
                ],
                response_format=FeedbackBatch
            )
            response.extend(batch_response.choices[0].message.parsed.items)
        # print("response:", response)
        return response
        
    def detect_issues(self, feedback: list[FeedbackIn]) -> list[DetectedIssue]:
        system_prompt = "You are an issue detection engine. Your task is to detect any issues in the feedback."
        batch_size: int = 10
        response: list[DetectedIssue] = []
        for i in range(0, len(feedback), batch_size):
            batch = feedback[i:i+batch_size]
            batch_text = "\n\n".join(f"Review ID: {item.review_id} \nClothing ID: {item.clothing_id} \nReview: {item.review_text}" for item in batch)
            batch_response = self.llm_request(
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": batch_text}
                ],
                response_format=DetectedIssueBatch
            )
            response.extend(batch_response.choices[0].message.parsed.items) 
        return response


