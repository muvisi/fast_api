
from pydantic import BaseModel, Field

class TravelRequirementResponse(BaseModel):
    visa_documentation: list[str] = Field(description="List of required visa documents")
    passport_requirements: list[str] = Field(description="List of passport validity and rule requirements")
    additional_documents: list[str] = Field(description="Other necessary items like health forms or insurance")
    travel_advisories: list[str] = Field(description="Relevant safety or entry warnings")