from tortoise.models import Model
from tortoise import fields
from uuid import uuid7
from . import leads
from enum import Enum


class EmailLeadStatus(str, Enum):
  FAILED = "failed"
  SUCCESS = "success"


class EmailLeads(Model):
  id = fields.UUIDField(
    pk=True,
    default=uuid7,
  )

  lead = fields.ForeignKeyField(leads.Leads, related_name="email_leads")
  email_subject = fields.TextField()
  email_body = fields.TextField()
  status = fields.CharEnumField(
    EmailLeadStatus,
    default=EmailLeadStatus.SUCCESS,
  )
  sent_at = fields.DateTimeField(null=True)
