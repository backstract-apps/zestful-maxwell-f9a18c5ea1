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


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Bags(BaseModel):
    user_id: Optional[Union[int, float]]=None
    brand: Optional[str]=None
    model_name: Optional[str]=None
    condition: Optional[str]=None
    purchase_price: Optional[float]=None
    current_value: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadBags(BaseModel):
    user_id: Optional[Union[int, float]]=None
    brand: Optional[str]=None
    model_name: Optional[str]=None
    condition: Optional[str]=None
    purchase_price: Optional[float]=None
    current_value: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class BagPhotos(BaseModel):
    bag_id: Optional[Union[int, float]]=None
    image_url: Optional[str]=None
    is_hero: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadBagPhotos(BaseModel):
    bag_id: Optional[Union[int, float]]=None
    image_url: Optional[str]=None
    is_hero: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class WishlistItems(BaseModel):
    user_id: Optional[Union[int, float]]=None
    brand: Optional[str]=None
    model_name: Optional[str]=None
    estimated_price: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadWishlistItems(BaseModel):
    user_id: Optional[Union[int, float]]=None
    brand: Optional[str]=None
    model_name: Optional[str]=None
    estimated_price: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostWishlistItems(BaseModel):
    user_id: Optional[Union[int, float]]=None
    brand: Optional[str]=None
    model_name: Optional[str]=None
    estimated_price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWishlistItemsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    brand: Optional[str]=None
    model_name: Optional[str]=None
    estimated_price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBagPhotos(BaseModel):
    bag_id: Optional[Union[int, float]]=None
    image_url: Optional[str]=None
    is_hero: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBagPhotosId(BaseModel):
    id: Union[int, float] = Field(...)
    bag_id: Optional[Union[int, float]]=None
    image_url: Optional[str]=None
    is_hero: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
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



class PostBags(BaseModel):
    user_id: Optional[Union[int, float]]=None
    brand: Optional[str]=None
    model_name: Optional[str]=None
    condition: Optional[str]=None
    purchase_price: Optional[Any]=None
    current_value: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBagsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    brand: Optional[str]=None
    model_name: Optional[str]=None
    condition: Optional[str]=None
    purchase_price: Optional[Any]=None
    current_value: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetWishlistItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_wishlist_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWishlistItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_wishlist_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBagPhotosIdQueryParams(BaseModel):
    """Query parameter validation for get_bag_photos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBagPhotosIdQueryParams(BaseModel):
    """Query parameter validation for delete_bag_photos_id"""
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


class GetBagsIdQueryParams(BaseModel):
    """Query parameter validation for get_bags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
