from sqlmodel import SQLModel, Field
from typing import List, Optional, Union

class User(SQLModel):
		id: Optional[int] = Field(primary_key=True)
		name: str = Field (index=True)
		email: str = Field (index=True, unique=True)
		passwordhash: str 
		