
from pydantic import BaseModel


class BatchResponse(BaseModel):
    status: str
    rows_predicted: int
    output_dir: str
