from typing import Optional
from pydantic import BaseModel, Field
from datetime import datetime

class P112Record(BaseModel):
    """Represents a row from the P112 (In-House Guests) report."""
    room: str = Field(..., alias="Room")
    guest_name: str = Field(..., alias="GuestName")
    arrival: Optional[str] = Field(None, alias="Arrival")
    departure: Optional[str] = Field(None, alias="Departure")
    adults: Optional[int] = Field(None, alias="Adults")
    children: Optional[int] = Field(None, alias="Children")
    resv_status: Optional[str] = Field(None, alias="ResvStatus")

    class Config:
        populate_by_name = True

class D110Record(BaseModel):
    """Represents a row from the D110 (Guest Registration) report or Identity scan."""
    room: str = Field(..., alias="Room")
    first_name: Optional[str] = Field(None, alias="FirstName")
    last_name: Optional[str] = Field(None, alias="LastName")
    identification_number: Optional[str] = Field(None, alias="IdentificationNumber")
    identification_type: Optional[str] = Field(None, alias="IdentificationType")
    nationality: Optional[str] = Field(None, alias="Nationality")
    date_of_birth: Optional[str] = Field(None, alias="DateOfBirth")

    class Config:
        populate_by_name = True

class BillingRecord(BaseModel):
    """Represents a row from the AD154 (Billing) report."""
    room: str = Field(..., alias="Room")
    bill_no: Optional[str] = Field(None, alias="BillNo")
    fiscal_bill_no: Optional[str] = Field(None, alias="FiscalBillNo")
    ft_debit: Optional[float] = Field(None, alias="FtDebit")
    ft_credit: Optional[float] = Field(None, alias="FtCredit")
    transaction_description: Optional[str] = Field(None, alias="TransactionDescription")

    class Config:
        populate_by_name = True

class ConsolidatedRecord(BaseModel):
    """Represents the final merged record for reporting."""
    room: str
    guest_name: str
    arrival: Optional[str]
    departure: Optional[str]
    resv_status: Optional[str]
    # From Identity
    identification_number: Optional[str]
    nationality: Optional[str]
    match_d110_found: bool = False
    match_technique: Optional[str] = "Unknown"
    match_confidence: int = 0
    # From Billing
    fiscal_bill_no: Optional[str]
    ft_debit: Optional[float]
