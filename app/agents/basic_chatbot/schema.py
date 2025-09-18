# agents/basic_chatbot/schema.py
from pydantic import BaseModel, Field
from typing import List, Literal


class Message(BaseModel):
    role: Literal["user", "assistant", "system"] = Field(
        description="Role of the message sender"
    )
    content: str = Field(description="The actual message content")


class ChatRequest(BaseModel):
    messages: List[Message] = Field(
        description="List of conversation messages in chronological order"
    )


class ChatResponse(BaseModel):
    messages: List[Message] = Field(
        description="Complete conversation history including the new AI response"
    )
    satisfaction_score: int = Field(
        description="Rate user satisfaction from 1-10 based on how well the request was handled"
    )
    happiness_level: Literal[
        "happy", "neutral", "frustrated", "excited", "confused"
    ] = Field(description="Overall emotional tone detected from the conversation")
    response_type: Literal[
        "informational", "conversational", "tool_usage", "problem_solving", "greeting"
    ] = Field(description="Category of response provided to the user")
    accuracy: int = Field(
        description="a score how accurately you are answering the questions out of 100"
    )
