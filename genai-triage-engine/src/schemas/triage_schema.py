from typing import Literal
from pydantic import BaseModel, Field

class FeedbackIn(BaseModel):
    review_id: int = Field(..., description="The unique identifier for the review.", alias="Review.ID")
    clothing_id: int = Field(..., description="The unique identifier for the clothing item. This value is to be used in the response", alias="Clothing.ID")
    age: int = Field(..., description="The age of the user providing the feedback.", ge=18, le=100, alias="Age")
    # title: str = Field(..., description="The title of the feedback.", alias="Title")
    # review_text: str = Field(..., description="The detailed review text provided by the user.", alias="Review.Text")
    review_text: str = Field(..., description="The detailed review text provided by the user.", alias="cleaned_full_text")
    rating: int = Field(..., description="The rating given by the user, ranging from 1 to 5.", ge=1, le=5, alias="Rating")
    recommended_ind: bool = Field(..., description="A boolean indicating whether the user recommends the clothing item or not.", alias="Recommended.IND")
    positive_feedback_count: int = Field(..., description="The count of people who found the feedback positive.", alias="Positive.Feedback.Count")
    division_name: str = Field(..., description="The name of the division to which the clothing item belongs.", alias="Division.Name")
    department_name: str = Field(..., description="The name of the department to which the clothing item belongs.", alias="Department.Name")
    class_name: str = Field(..., description="The type of clothing item, e.g., 'Dresses', 'Tops', etc.", alias="Class.Name")
    
class FeedbackAnalysis(BaseModel):
    review_id: int = Field(..., description="The unique identifier for the review.", alias="Review.ID")
    clothing_id: int = Field(..., description="The unique identifier for the clothing item.", alias="Clothing.ID")
    sentiment: Literal['Positive', 'Negative', 'Neutral'] = Field(..., description="The sentiment of the feedback.")
    issue_detected: bool = Field(..., description="A boolean indicating whether feedback provided an issue.")

class FeedbackBatch(BaseModel):
    items: list[FeedbackAnalysis]

class DetectedIssue(BaseModel):
    review_id: int = Field(..., description="The unique identifier for the review.", alias="Review.ID")
    clothing_id: int = Field(..., description="The unique identifier for the clothing item.")
    category: str = Field(..., description="The category of the issue detected in the feedback.")
    severity: Literal['Low', 'Medium', 'High'] = Field(..., description="The severity the issue is rated.")
    mixed: bool = Field(..., description="A boolean indicating if there are multiple issues detected.")
    specifics: list[str] = Field(..., description="A list of specific details about the issues detected.")

class DetectedIssueBatch(BaseModel):
    items: list[DetectedIssue]
    
class CustomerResponse(BaseModel):
    review_id: int = Field(..., description="The unique identifier for the review.", alias="Review.ID")
    clothing_id: int = Field(..., description="The unique identifier for the clothing item.")
    response_text: str = Field(..., description="The response text provided to the customer.")
    