from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_collaborators(db: Session):

    query = db.query(models.Collaborators)

    collaborators_all = query.all()
    collaborators_all = (
        [new_data.to_dict() for new_data in collaborators_all]
        if collaborators_all
        else collaborators_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collaborators_all": collaborators_all},
    }
    return res


async def post_collaborators(db: Session, raw_data: schemas.PostCollaborators):
    trip_id: int = raw_data.trip_id
    user_id: int = raw_data.user_id
    permission_level: str = raw_data.permission_level
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "trip_id": trip_id,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "permission_level": permission_level,
    }
    new_collaborators = models.Collaborators(**record_to_be_added)
    db.add(new_collaborators)
    db.commit()
    db.refresh(new_collaborators)
    collaborators_inserted_record = new_collaborators.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collaborators_inserted_record": collaborators_inserted_record},
    }
    return res


async def get_activities(db: Session):

    query = db.query(models.Activities)

    activities_all = query.all()
    activities_all = (
        [new_data.to_dict() for new_data in activities_all]
        if activities_all
        else activities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_all": activities_all},
    }
    return res


async def delete_trips_id(db: Session, id: int):

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trips_deleted = record_to_delete.to_dict()
    else:
        trips_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_deleted": trips_deleted},
    }
    return res


async def delete_collaborators_trip_id(db: Session, trip_id: int):

    query = db.query(models.Collaborators)
    query = query.filter(and_(models.Collaborators.trip_id == trip_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        collaborators_deleted = record_to_delete.to_dict()
    else:
        collaborators_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collaborators_deleted": collaborators_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_day_plans(db: Session, raw_data: schemas.PostDayPlans):
    trip_id: int = raw_data.trip_id
    plan_date_dt: datetime.date = convert_to_datetime(raw_data.plan_date_dt)
    day_index: int = raw_data.day_index
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "notes": notes,
        "trip_id": trip_id,
        "day_index": day_index,
        "plan_date_dt": plan_date_dt,
        "created_at_dt": created_at_dt,
    }
    new_day_plans = models.DayPlans(**record_to_be_added)
    db.add(new_day_plans)
    db.commit()
    db.refresh(new_day_plans)
    day_plans_inserted_record = new_day_plans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"day_plans_inserted_record": day_plans_inserted_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_trips(db: Session):

    query = db.query(models.Trips)

    trips_all = query.all()
    trips_all = (
        [new_data.to_dict() for new_data in trips_all] if trips_all else trips_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_all": trips_all},
    }
    return res


async def get_day_plans(db: Session):

    query = db.query(models.DayPlans)

    day_plans_all = query.all()
    day_plans_all = (
        [new_data.to_dict() for new_data in day_plans_all]
        if day_plans_all
        else day_plans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"day_plans_all": day_plans_all},
    }
    return res


async def get_trips_id(db: Session, id: int):

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    trips_one = query.first()

    trips_one = (
        (trips_one.to_dict() if hasattr(trips_one, "to_dict") else vars(trips_one))
        if trips_one
        else trips_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_one": trips_one},
    }
    return res


async def get_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    activities_one = query.first()

    activities_one = (
        (
            activities_one.to_dict()
            if hasattr(activities_one, "to_dict")
            else vars(activities_one)
        )
        if activities_one
        else activities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_one": activities_one},
    }
    return res


async def get_day_plans_id(db: Session, id: int):

    query = db.query(models.DayPlans)
    query = query.filter(and_(models.DayPlans.id == id))

    day_plans_one = query.first()

    day_plans_one = (
        (
            day_plans_one.to_dict()
            if hasattr(day_plans_one, "to_dict")
            else vars(day_plans_one)
        )
        if day_plans_one
        else day_plans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"day_plans_one": day_plans_one},
    }
    return res


async def get_collaborators_trip_id(db: Session, trip_id: int):

    query = db.query(models.Collaborators)
    query = query.filter(and_(models.Collaborators.trip_id == trip_id))

    collaborators_one = query.first()

    collaborators_one = (
        (
            collaborators_one.to_dict()
            if hasattr(collaborators_one, "to_dict")
            else vars(collaborators_one)
        )
        if collaborators_one
        else collaborators_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collaborators_one": collaborators_one},
    }
    return res


async def post_trips(db: Session, raw_data: schemas.PostTrips):
    user_id: int = raw_data.user_id
    title: str = raw_data.title
    primary_destination: str = raw_data.primary_destination
    start_date_dt: datetime.date = convert_to_datetime(raw_data.start_date_dt)
    end_date_dt: datetime.date = convert_to_datetime(raw_data.end_date_dt)

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "end_date_dt": end_date_dt,
        "start_date_dt": start_date_dt,
        "primary_destination": primary_destination,
    }
    new_trips = models.Trips(**record_to_be_added)
    db.add(new_trips)
    db.commit()
    db.refresh(new_trips)
    trips_inserted_record = new_trips.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_inserted_record": trips_inserted_record},
    }
    return res


async def post_activities(db: Session, raw_data: schemas.PostActivities):
    day_plan_id: int = raw_data.day_plan_id
    title: str = raw_data.title
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    coordinates_json: str = raw_data.coordinates_json
    order_index: int = raw_data.order_index

    record_to_be_added = {
        "title": title,
        "day_plan_id": day_plan_id,
        "order_index": order_index,
        "start_time_dt": start_time_dt,
        "coordinates_json": coordinates_json,
    }
    new_activities = models.Activities(**record_to_be_added)
    db.add(new_activities)
    db.commit()
    db.refresh(new_activities)
    activities_inserted_record = new_activities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_inserted_record": activities_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    display_name: str = raw_data.display_name
    is_verified: int = raw_data.is_verified
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "is_verified": is_verified,
        "display_name": display_name,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_trips_id(db: Session, raw_data: schemas.PutTripsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    title: str = raw_data.title
    primary_destination: str = raw_data.primary_destination
    start_date_dt: datetime.date = convert_to_datetime(raw_data.start_date_dt)
    end_date_dt: datetime.date = convert_to_datetime(raw_data.end_date_dt)

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))
    trips_edited_record = query.first()

    if trips_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "end_date_dt": end_date_dt,
            "start_date_dt": start_date_dt,
            "primary_destination": primary_destination,
        }.items():
            setattr(trips_edited_record, key, value)

        db.commit()
        db.refresh(trips_edited_record)

        trips_edited_record = (
            trips_edited_record.to_dict()
            if hasattr(trips_edited_record, "to_dict")
            else vars(trips_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_edited_record": trips_edited_record},
    }
    return res


async def put_activities_id(db: Session, raw_data: schemas.PutActivitiesId):
    id: int = raw_data.id
    day_plan_id: int = raw_data.day_plan_id
    title: str = raw_data.title
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    coordinates_json: str = raw_data.coordinates_json
    order_index: int = raw_data.order_index

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))
    activities_edited_record = query.first()

    if activities_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "day_plan_id": day_plan_id,
            "order_index": order_index,
            "start_time_dt": start_time_dt,
            "coordinates_json": coordinates_json,
        }.items():
            setattr(activities_edited_record, key, value)

        db.commit()
        db.refresh(activities_edited_record)

        activities_edited_record = (
            activities_edited_record.to_dict()
            if hasattr(activities_edited_record, "to_dict")
            else vars(activities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_edited_record": activities_edited_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    display_name: str = raw_data.display_name
    is_verified: int = raw_data.is_verified
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "is_verified": is_verified,
            "display_name": display_name,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_day_plans_id(db: Session, raw_data: schemas.PutDayPlansId):
    id: int = raw_data.id
    trip_id: int = raw_data.trip_id
    plan_date_dt: datetime.date = convert_to_datetime(raw_data.plan_date_dt)
    day_index: int = raw_data.day_index
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.DayPlans)
    query = query.filter(and_(models.DayPlans.id == id))
    day_plans_edited_record = query.first()

    if day_plans_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "trip_id": trip_id,
            "day_index": day_index,
            "plan_date_dt": plan_date_dt,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(day_plans_edited_record, key, value)

        db.commit()
        db.refresh(day_plans_edited_record)

        day_plans_edited_record = (
            day_plans_edited_record.to_dict()
            if hasattr(day_plans_edited_record, "to_dict")
            else vars(day_plans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"day_plans_edited_record": day_plans_edited_record},
    }
    return res


async def put_collaborators_trip_id(
    db: Session, raw_data: schemas.PutCollaboratorsTripId
):
    trip_id: int = raw_data.trip_id
    user_id: int = raw_data.user_id
    permission_level: str = raw_data.permission_level
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Collaborators)
    query = query.filter(and_(models.Collaborators.trip_id == trip_id))
    collaborators_edited_record = query.first()

    if collaborators_edited_record:
        for key, value in {
            "trip_id": trip_id,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "permission_level": permission_level,
        }.items():
            setattr(collaborators_edited_record, key, value)

        db.commit()
        db.refresh(collaborators_edited_record)

        collaborators_edited_record = (
            collaborators_edited_record.to_dict()
            if hasattr(collaborators_edited_record, "to_dict")
            else vars(collaborators_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collaborators_edited_record": collaborators_edited_record},
    }
    return res


async def delete_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activities_deleted = record_to_delete.to_dict()
    else:
        activities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_deleted": activities_deleted},
    }
    return res


async def delete_day_plans_id(db: Session, id: int):

    query = db.query(models.DayPlans)
    query = query.filter(and_(models.DayPlans.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        day_plans_deleted = record_to_delete.to_dict()
    else:
        day_plans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"day_plans_deleted": day_plans_deleted},
    }
    return res
