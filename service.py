from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_wishlist_items(request: Request, db: Session):

    query = db.query(models.WishlistItems)

    wishlist_items_all = query.all()
    wishlist_items_all = (
        [new_data.to_dict() for new_data in wishlist_items_all]
        if wishlist_items_all
        else wishlist_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wishlist_items_all": wishlist_items_all},
    }
    return res


async def get_wishlist_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.WishlistItems)
    query = query.filter(and_(models.WishlistItems.id == id))

    wishlist_items_one = query.first()

    wishlist_items_one = (
        (
            wishlist_items_one.to_dict()
            if hasattr(wishlist_items_one, "to_dict")
            else vars(wishlist_items_one)
        )
        if wishlist_items_one
        else wishlist_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wishlist_items_one": wishlist_items_one},
    }
    return res


async def post_wishlist_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostWishlistItems,
):
    user_id: Union[int, float] = raw_data.user_id
    brand: str = raw_data.brand
    model_name: str = raw_data.model_name
    estimated_price: float = raw_data.estimated_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "brand": brand,
        "user_id": user_id,
        "model_name": model_name,
        "created_at_dt": created_at_dt,
        "estimated_price": estimated_price,
    }
    new_wishlist_items = models.WishlistItems(**record_to_be_added)
    db.add(new_wishlist_items)
    db.commit()
    db.refresh(new_wishlist_items)
    wishlist_items_inserted_record = new_wishlist_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wishlist_items_inserted_record": wishlist_items_inserted_record},
    }
    return res


async def put_wishlist_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutWishlistItemsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    brand: str = raw_data.brand
    model_name: str = raw_data.model_name
    estimated_price: float = raw_data.estimated_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.WishlistItems)
    query = query.filter(and_(models.WishlistItems.id == id))
    wishlist_items_edited_record = query.first()

    if wishlist_items_edited_record:
        for key, value in {
            "id": id,
            "brand": brand,
            "user_id": user_id,
            "model_name": model_name,
            "created_at_dt": created_at_dt,
            "estimated_price": estimated_price,
        }.items():
            setattr(wishlist_items_edited_record, key, value)

        db.commit()

        db.refresh(wishlist_items_edited_record)

        wishlist_items_edited_record = (
            wishlist_items_edited_record.to_dict()
            if hasattr(wishlist_items_edited_record, "to_dict")
            else vars(wishlist_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wishlist_items_edited_record": wishlist_items_edited_record},
    }
    return res


async def delete_wishlist_items_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.WishlistItems)
    query = query.filter(and_(models.WishlistItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        wishlist_items_deleted = record_to_delete.to_dict()
    else:
        wishlist_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wishlist_items_deleted": wishlist_items_deleted},
    }
    return res


async def get_bag_photos(request: Request, db: Session):

    query = db.query(models.BagPhotos)

    bag_photos_all = query.all()
    bag_photos_all = (
        [new_data.to_dict() for new_data in bag_photos_all]
        if bag_photos_all
        else bag_photos_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bag_photos_all": bag_photos_all},
    }
    return res


async def get_bag_photos_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.BagPhotos)
    query = query.filter(and_(models.BagPhotos.id == id))

    bag_photos_one = query.first()

    bag_photos_one = (
        (
            bag_photos_one.to_dict()
            if hasattr(bag_photos_one, "to_dict")
            else vars(bag_photos_one)
        )
        if bag_photos_one
        else bag_photos_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bag_photos_one": bag_photos_one},
    }
    return res


async def post_bag_photos(
    request: Request,
    db: Session,
    raw_data: schemas.PostBagPhotos,
):
    bag_id: Union[int, float] = raw_data.bag_id
    image_url: str = raw_data.image_url
    is_hero: Union[int, float] = raw_data.is_hero
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "bag_id": bag_id,
        "is_hero": is_hero,
        "image_url": image_url,
        "created_at_dt": created_at_dt,
    }
    new_bag_photos = models.BagPhotos(**record_to_be_added)
    db.add(new_bag_photos)
    db.commit()
    db.refresh(new_bag_photos)
    bag_photos_inserted_record = new_bag_photos.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bag_photos_inserted_record": bag_photos_inserted_record},
    }
    return res


async def put_bag_photos_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBagPhotosId,
):
    id: Union[int, float] = raw_data.id
    bag_id: Union[int, float] = raw_data.bag_id
    image_url: str = raw_data.image_url
    is_hero: Union[int, float] = raw_data.is_hero
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.BagPhotos)
    query = query.filter(and_(models.BagPhotos.id == id))
    bag_photos_edited_record = query.first()

    if bag_photos_edited_record:
        for key, value in {
            "id": id,
            "bag_id": bag_id,
            "is_hero": is_hero,
            "image_url": image_url,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(bag_photos_edited_record, key, value)

        db.commit()

        db.refresh(bag_photos_edited_record)

        bag_photos_edited_record = (
            bag_photos_edited_record.to_dict()
            if hasattr(bag_photos_edited_record, "to_dict")
            else vars(bag_photos_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bag_photos_edited_record": bag_photos_edited_record},
    }
    return res


async def delete_bag_photos_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.BagPhotos)
    query = query.filter(and_(models.BagPhotos.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bag_photos_deleted = record_to_delete.to_dict()
    else:
        bag_photos_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bag_photos_deleted": bag_photos_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """TfmfoYdO3uHT3q_92YT_UZkmkWXotKTfqot3zYtq-rI=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": user_profile},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJzaHZhbXRlc3RpbmcwMTExMTExQHlvcG1haWwuY29tIiwgInVzZXJfaWQiOiAiNzZhMmYxOTdmNGU1NGZmNThmM2Q3ZWRiOTg4OGZhYjMiLCAib3JnX2lkIjogIk5BIiwgInN0YXRlIjogInNpZ251cCIsICJyb2xlX25hbWUiOiAiTkEiLCAicm9sZV9pZCI6ICJOQSIsICJwbGFuX2lkIjogIjExMiIsICJhY2NvdW50X3ZlcmlmaWVkIjogIjEiLCAiYWNjb3VudF9zdGF0dXMiOiAiMCIsICJ1c2VyX25hbWUiOiAiNzZhMmYxOTdmNGU1NGZmNThmM2Q3ZWRiOTg4OGZhYjMiLCAic2lnbnVwX3F1ZXN0aW9uIjogMCwgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3NzU2NDcxMzAsICJleHBpcnlfdGltZSI6IDE3NzU2NDcxMzB9441alqFPn5acawmZi3iU8yS_V7irp1-p96qVdZCSr_RqoKCTTlYtO10Axo2Z-_SQ-3qt_ixXgEj7xlxcoQt4Cw",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://api.beemerbenzbentley.site/sigma/api/v1/sso/auth/google/login?collection_id=coll_62e44ec9054b4c6c8b8fb853d9315f8a",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_users(request: Request, db: Session):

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


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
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


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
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


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def get_bags(request: Request, db: Session):

    query = db.query(models.Bags)

    bags_all = query.all()
    bags_all = [new_data.to_dict() for new_data in bags_all] if bags_all else bags_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bags_all": bags_all},
    }
    return res


async def get_bags_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Bags)
    query = query.filter(and_(models.Bags.id == id))

    bags_one = query.first()

    bags_one = (
        (bags_one.to_dict() if hasattr(bags_one, "to_dict") else vars(bags_one))
        if bags_one
        else bags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bags_one": bags_one},
    }
    return res


async def post_bags(
    request: Request,
    db: Session,
    raw_data: schemas.PostBags,
):
    user_id: Union[int, float] = raw_data.user_id
    brand: str = raw_data.brand
    model_name: str = raw_data.model_name
    condition: str = raw_data.condition
    purchase_price: float = raw_data.purchase_price
    current_value: float = raw_data.current_value
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "brand": brand,
        "user_id": user_id,
        "condition": condition,
        "model_name": model_name,
        "created_at_dt": created_at_dt,
        "current_value": current_value,
        "purchase_price": purchase_price,
    }
    new_bags = models.Bags(**record_to_be_added)
    db.add(new_bags)
    db.commit()
    db.refresh(new_bags)
    bags_inserted_record = new_bags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bags_inserted_record": bags_inserted_record},
    }
    return res


async def put_bags_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBagsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    brand: str = raw_data.brand
    model_name: str = raw_data.model_name
    condition: str = raw_data.condition
    purchase_price: float = raw_data.purchase_price
    current_value: float = raw_data.current_value
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Bags)
    query = query.filter(and_(models.Bags.id == id))
    bags_edited_record = query.first()

    if bags_edited_record:
        for key, value in {
            "id": id,
            "brand": brand,
            "user_id": user_id,
            "condition": condition,
            "model_name": model_name,
            "created_at_dt": created_at_dt,
            "current_value": current_value,
            "purchase_price": purchase_price,
        }.items():
            setattr(bags_edited_record, key, value)

        db.commit()

        db.refresh(bags_edited_record)

        bags_edited_record = (
            bags_edited_record.to_dict()
            if hasattr(bags_edited_record, "to_dict")
            else vars(bags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bags_edited_record": bags_edited_record},
    }
    return res


async def delete_bags_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Bags)
    query = query.filter(and_(models.Bags.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bags_deleted = record_to_delete.to_dict()
    else:
        bags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bags_deleted": bags_deleted},
    }
    return res


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    display_name: str = raw_data.display_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "display_name": display_name,
        "created_at_dt": created_at_dt,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    display_name: str = raw_data.display_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "display_name": display_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """TfmfoYdO3uHT3q_92YT_UZkmkWXotKTfqot3zYtq-rI="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    record_to_be_added = {"email": user_identity, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """TfmfoYdO3uHT3q_92YT_UZkmkWXotKTfqot3zYtq-rI="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
