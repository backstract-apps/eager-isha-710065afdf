from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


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


async def get_contact_submissions(request: Request, db: Session):

    query = db.query(models.ContactSubmissions)

    contact_submissions_all = query.all()
    contact_submissions_all = (
        [new_data.to_dict() for new_data in contact_submissions_all]
        if contact_submissions_all
        else contact_submissions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_submissions_all": contact_submissions_all},
    }
    return res


async def get_contact_submissions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ContactSubmissions)
    query = query.filter(and_(models.ContactSubmissions.id == id))

    contact_submissions_one = query.first()

    contact_submissions_one = (
        (
            contact_submissions_one.to_dict()
            if hasattr(contact_submissions_one, "to_dict")
            else vars(contact_submissions_one)
        )
        if contact_submissions_one
        else contact_submissions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_submissions_one": contact_submissions_one},
    }
    return res


async def post_contact_submissions(
    request: Request,
    db: Session,
    raw_data: schemas.PostContactSubmissions,
):
    setting_id: Union[int, float] = raw_data.setting_id
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    contact_number: str = raw_data.contact_number
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "full_name": full_name,
        "setting_id": setting_id,
        "created_at_dt": created_at_dt,
        "contact_number": contact_number,
    }
    new_contact_submissions = models.ContactSubmissions(**record_to_be_added)
    db.add(new_contact_submissions)
    db.commit()
    # db.refresh(new_contact_submissions)
    contact_submissions_inserted_record = new_contact_submissions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "contact_submissions_inserted_record": contact_submissions_inserted_record
        },
    }
    return res


async def put_contact_submissions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutContactSubmissionsId,
):
    id: Union[int, float] = raw_data.id
    setting_id: Union[int, float] = raw_data.setting_id
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    contact_number: str = raw_data.contact_number
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ContactSubmissions)
    query = query.filter(and_(models.ContactSubmissions.id == id))
    contact_submissions_edited_record = query.first()

    if contact_submissions_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "full_name": full_name,
            "setting_id": setting_id,
            "created_at_dt": created_at_dt,
            "contact_number": contact_number,
        }.items():
            setattr(contact_submissions_edited_record, key, value)

        db.commit()

        # db.refresh(contact_submissions_edited_record)

        contact_submissions_edited_record = (
            contact_submissions_edited_record.to_dict()
            if hasattr(contact_submissions_edited_record, "to_dict")
            else vars(contact_submissions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "contact_submissions_edited_record": contact_submissions_edited_record
        },
    }
    return res


async def delete_contact_submissions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ContactSubmissions)
    query = query.filter(and_(models.ContactSubmissions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        contact_submissions_deleted = record_to_delete.to_dict()
    else:
        contact_submissions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_submissions_deleted": contact_submissions_deleted},
    }
    return res


async def get_system_settings(request: Request, db: Session):

    query = db.query(models.SystemSettings)

    system_settings_all = query.all()
    system_settings_all = (
        [new_data.to_dict() for new_data in system_settings_all]
        if system_settings_all
        else system_settings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_settings_all": system_settings_all},
    }
    return res


async def get_system_settings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.SystemSettings)
    query = query.filter(and_(models.SystemSettings.id == id))

    system_settings_one = query.first()

    system_settings_one = (
        (
            system_settings_one.to_dict()
            if hasattr(system_settings_one, "to_dict")
            else vars(system_settings_one)
        )
        if system_settings_one
        else system_settings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_settings_one": system_settings_one},
    }
    return res


async def post_system_settings(
    request: Request,
    db: Session,
    raw_data: schemas.PostSystemSettings,
):
    form_title: str = raw_data.form_title
    success_message: str = raw_data.success_message
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "form_title": form_title,
        "created_at_dt": created_at_dt,
        "success_message": success_message,
    }
    new_system_settings = models.SystemSettings(**record_to_be_added)
    db.add(new_system_settings)
    db.commit()
    # db.refresh(new_system_settings)
    system_settings_inserted_record = new_system_settings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_settings_inserted_record": system_settings_inserted_record},
    }
    return res


async def put_system_settings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSystemSettingsId,
):
    id: Union[int, float] = raw_data.id
    form_title: str = raw_data.form_title
    success_message: str = raw_data.success_message
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SystemSettings)
    query = query.filter(and_(models.SystemSettings.id == id))
    system_settings_edited_record = query.first()

    if system_settings_edited_record:
        for key, value in {
            "id": id,
            "form_title": form_title,
            "created_at_dt": created_at_dt,
            "success_message": success_message,
        }.items():
            setattr(system_settings_edited_record, key, value)

        db.commit()

        # db.refresh(system_settings_edited_record)

        system_settings_edited_record = (
            system_settings_edited_record.to_dict()
            if hasattr(system_settings_edited_record, "to_dict")
            else vars(system_settings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_settings_edited_record": system_settings_edited_record},
    }
    return res


async def delete_system_settings_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.SystemSettings)
    query = query.filter(and_(models.SystemSettings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        system_settings_deleted = record_to_delete.to_dict()
    else:
        system_settings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_settings_deleted": system_settings_deleted},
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

        # db.refresh(users_edited_record)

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
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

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

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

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

    secret_key = """fkjghdfjkhgkjfdhlghkdfh"""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 43200),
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


async def post_platform_auth_package_mayson_auth_otp_email_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthOtpEmailLogin,
):
    email: str = raw_data.email

    login_status: str = "Login initiated"

    random_otp = random.randint(int(100000), int(999999))

    record_to_be_added = {"otp": random_otp, "email": email}
    new_mayson_platform_auth_otp = models.MaysonPlatformAuthOtp(**record_to_be_added)
    db.add(new_mayson_platform_auth_otp)
    db.commit()
    # db.refresh(new_mayson_platform_auth_otp)
    post_user_otp = new_mayson_platform_auth_otp.to_dict()

    random_string = str(random_otp)

    email_body = "dear_user_code" + " " + random_string + " " + "end_user_code"

    msg = MIMEMultipart()
    msg["From"] = "abhigyan.pal@backstract.io"
    msg["To"] = "abhigyan.pal@backstract.io"
    msg["Subject"] = "Mayson User Registeration"
    body = random_string
    msg.attach(MIMEText(body, "html"))
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login("abhigyan.pal@backstract.io", "oxwdkgqzafxcxmuw")
    server.sendmail(
        "abhigyan.pal@backstract.io", "abhigyan.pal@backstract.io", msg.as_string()
    )
    server.quit()

    login_status = "OTP sent to email. Please verify login by going to /verify"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"login_status": login_status},
    }
    return res


async def post_platform_auth_package_mayson_auth_otp_email_verify(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthOtpEmailVerify,
):
    email: str = raw_data.email
    otp: str = raw_data.otp

    query = db.query(models.MaysonPlatformAuth)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    latest_user = {}  # Creating new dict

    # update latest user

    try:
        latest_user = (
            db.query(models.MaysonPlatformAuthOtp)
            .order_by(models.MaysonPlatformAuthOtp.created_at.desc())
            .limit(1)
            .first()
        )

        latest_user = latest_user.to_dict() if latest_user else None
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    # http exception if otp not match

    try:
        if latest_user["otp"] != otp:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=f"Unauthorized. OTP Verification failed latest_user.otp: {latest_user}, otp: {otp}",
            )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

    user_otp = query.first()

    user_otp = (
        (user_otp.to_dict() if hasattr(user_otp, "to_dict") else vars(user_otp))
        if user_otp
        else user_otp
    )

    import jwt
    from datetime import timezone

    secret_key = """fkjghdfjkhgkjfdhlghkdfh"""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 43200),
        "data": latest_user,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    res = {"status": 200, "message": "Login successful", "data": {"jwt": generated_jwt}}
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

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
    new_mayson_platform_auth = models.MaysonPlatformAuth(**record_to_be_added)
    db.add(new_mayson_platform_auth)
    db.commit()
    # db.refresh(new_mayson_platform_auth)
    post_user_record = new_mayson_platform_auth.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
