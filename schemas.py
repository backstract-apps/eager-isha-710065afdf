from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ContactSubmissions(BaseModel):
    setting_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    contact_number: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadContactSubmissions(BaseModel):
    setting_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    contact_number: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SystemSettings(BaseModel):
    form_title: Optional[str]=None
    success_message: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSystemSettings(BaseModel):
    form_title: Optional[str]=None
    success_message: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostContactSubmissions(BaseModel):
    setting_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    contact_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactSubmissionsId(BaseModel):
    id: Union[int, float] = Field(...)
    setting_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    contact_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSystemSettings(BaseModel):
    form_title: Optional[str]=None
    success_message: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSystemSettingsId(BaseModel):
    id: Union[int, float] = Field(...)
    form_title: Optional[str]=None
    success_message: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthOtpEmailLogin(BaseModel):
    email: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthOtpEmailVerify(BaseModel):
    email: str = Field(..., max_length=100)
    otp: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetContactSubmissionsIdQueryParams(BaseModel):
    """Query parameter validation for get_contact_submissions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteContactSubmissionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_contact_submissions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSystemSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_system_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSystemSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_system_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
