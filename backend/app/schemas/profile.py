
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

ExperienceLevel = Literal[
    "beginner",
    "intermediate",
    "advanced"
]

ResponseLanguage = Literal[
    "roman_urdu",
    "english"
]


class ProfileUpdate(BaseModel):
    experience_level: ExperienceLevel | None = None

    learning_goal: str | None = Field(
        default=None,
        max_length=500
    )

    preferred_response_language: ResponseLanguage | None = None

    @model_validator(mode="after")
    def validate_required_updates(self):
        if (
            "experience_level" in self.model_fields_set
            and self.experience_level is None
        ):
            raise ValueError("Experience level cannot be null.")

        if (
            "preferred_response_language" in self.model_fields_set
            and self.preferred_response_language is None
        ):
            raise ValueError("Response language cannot be null.")

        return self


class ProfileResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    experience_level: ExperienceLevel
    learning_goal: str | None
    preferred_response_language: ResponseLanguage
