from pydantic import BaseModel, Field
from typing import Optional


class Child(BaseModel):
    """Data model for a child"""
    id: int = Field(..., description="Unique identifier for the child", gt=0)
    age: int = Field(..., description="Age of the child (used for ordering)", ge=0, le=18)
    name: str = Field(..., description="Full name of the child", min_length=1, max_length=100)
    gender: str = Field(..., description="Gender of the child (male or female)", pattern="^(male|female)$")
    city: str = Field(..., description="Colombian city where the child lives", min_length=2, max_length=100)

    class Config:
        json_schema_extra = {
            "example": {
                "id": 1001,
                "age": 10,
                "name": "Juan Pérez",
                "gender": "male",
                "city": "Bogotá"
            }
        }


class ChildUpdate(BaseModel):
    """Model for updating a child (all fields optional except id)"""
    age: Optional[int] = Field(None, description="Age of the child", ge=0, le=18)
    name: Optional[str] = Field(None, description="Full name of the child", min_length=1, max_length=100)
    gender: Optional[str] = Field(None, description="Gender of the child (male or female)", pattern="^(male|female)$")
    city: Optional[str] = Field(None, description="Colombian city where the child lives", min_length=2, max_length=100)

    class Config:
        json_schema_extra = {
            "example": {
                "age": 11,
                "name": "Juan Pérez Actualizado",
                "gender": "male",
                "city": "Medellín"
            }
        }


class ChildResponse(Child):
    """Modelo de respuesta para un niño"""
    pass


class MessageResponse(BaseModel):
    """Modelo de respuesta para mensajes"""
    message: str


class CityGenderReportItem(BaseModel):
    """Data model for city and gender report item"""
    city: str = Field(..., description="Name of the Colombian city")
    male_count: int = Field(..., description="Number of male children in the city")
    female_count: int = Field(..., description="Number of female children in the city")
    total: int = Field(..., description="Total number of children in the city")


class CityGenderReportResponse(BaseModel):
    """Response model for city and gender report"""
    report: list[CityGenderReportItem] = Field(..., description="List of cities with gender counts")
    total_children: int = Field(..., description="Total number of children in the report")
    total_cities: int = Field(..., description="Total number of unique cities")


class ErrorResponse(BaseModel):
    """Error response model"""
    detail: str