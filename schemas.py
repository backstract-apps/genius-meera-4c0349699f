from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    display_name: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    display_name: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Trips(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    primary_destination: Optional[str]=None
    start_date_dt: Optional[datetime.date]=None
    end_date_dt: Optional[datetime.date]=None


class ReadTrips(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    primary_destination: Optional[str]=None
    start_date_dt: Optional[datetime.date]=None
    end_date_dt: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class DayPlans(BaseModel):
    trip_id: Optional[int]=None
    plan_date_dt: Optional[datetime.date]=None
    day_index: Optional[int]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadDayPlans(BaseModel):
    trip_id: Optional[int]=None
    plan_date_dt: Optional[datetime.date]=None
    day_index: Optional[int]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    day_plan_id: Optional[int]=None
    title: Optional[str]=None
    start_time_dt: Optional[Any]=None
    coordinates_json: Optional[str]=None
    order_index: Optional[int]=None


class ReadActivities(BaseModel):
    day_plan_id: Optional[int]=None
    title: Optional[str]=None
    start_time_dt: Optional[Any]=None
    coordinates_json: Optional[str]=None
    order_index: Optional[int]=None
    class Config:
        from_attributes = True


class Collaborators(BaseModel):
    trip_id: int
    user_id: int
    permission_level: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCollaborators(BaseModel):
    trip_id: int
    user_id: int
    permission_level: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostCollaborators(BaseModel):
    trip_id: int = Field(...)
    user_id: int = Field(...)
    permission_level: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDayPlans(BaseModel):
    trip_id: Optional[int]=None
    plan_date_dt: Optional[Any]=None
    day_index: Optional[int]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTrips(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    primary_destination: Optional[str]=None
    start_date_dt: Optional[Any]=None
    end_date_dt: Optional[Any]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    day_plan_id: Optional[int]=None
    title: Optional[str]=None
    start_time_dt: Optional[str]=None
    coordinates_json: Optional[str]=None
    order_index: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    display_name: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTripsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    title: Optional[str]=None
    primary_destination: Optional[str]=None
    start_date_dt: Optional[Any]=None
    end_date_dt: Optional[Any]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: int = Field(...)
    day_plan_id: Optional[int]=None
    title: Optional[str]=None
    start_time_dt: Optional[str]=None
    coordinates_json: Optional[str]=None
    order_index: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    display_name: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDayPlansId(BaseModel):
    id: int = Field(...)
    trip_id: Optional[int]=None
    plan_date_dt: Optional[Any]=None
    day_index: Optional[int]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCollaboratorsTripId(BaseModel):
    trip_id: int = Field(...)
    user_id: int = Field(...)
    permission_level: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteTripsIdQueryParams(BaseModel):
    """Query parameter validation for delete_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCollaboratorsTripIdQueryParams(BaseModel):
    """Query parameter validation for delete_collaborators_trip_id"""
    trip_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTripsIdQueryParams(BaseModel):
    """Query parameter validation for get_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDayPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_day_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCollaboratorsTripIdQueryParams(BaseModel):
    """Query parameter validation for get_collaborators_trip_id"""
    trip_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDayPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_day_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
