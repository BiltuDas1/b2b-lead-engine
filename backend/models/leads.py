from tortoise import fields
from tortoise.models import Model
from uuid import uuid7
from enum import Enum


class Leads(Model):
  id = fields.UUIDField(
    pk=True,
    default=uuid7,
  )
  company_name = fields.CharField(max_length=255)
  company_website = fields.CharField(max_length=2048, null=True)
  industry = fields.CharField(max_length=255, null=True)
  business_domain = fields.CharField(max_length=255, null=True)
  designation = fields.CharField(max_length=255, null=True)
  email = fields.CharField(max_length=255, unique=True)
  country = fields.CharField(max_length=255, null=True)
  notes = fields.TextField(null=True)
  created_at = fields.DatetimeField(auto_now_add=True)

  @classmethod
  async def without_email_records(cls):
    return await cls.filter(email_leads__isnull=True)


class LeadRecordStatus(str, Enum):
  IN_PROGRESS = "in_progress"
  FAILED = "failed"
  SUCCESS = "success"


class LeadRecords(Model):
  id = fields.UUIDField(
    pk=True,
    default=uuid7,
  )
  filename = fields.CharField(max_length=255, unique=True)
  status = fields.CharEnumField(LeadRecordStatus, default=LeadRecordStatus.IN_PROGRESS)
  created_at = fields.DatetimeField(auto_now_add=True)
  updated_at = fields.DatetimeField(auto_now=True)
