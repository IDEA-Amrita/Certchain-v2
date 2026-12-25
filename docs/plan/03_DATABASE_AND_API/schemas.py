"""Pydantic v2 request/response contract for CertChain /api/v1. Copy to apps/api/certchain/schemas.py in Phase 0."""
from datetime import date, datetime
from typing import Any, Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, HttpUrl, model_validator

Role = Literal["owner", "admin", "editor", "viewer"]
Scope = Literal["events:read", "events:write", "templates:read", "batches:read", "batches:write",
                "certificates:read", "certificates:issue", "certificates:revoke", "webhooks:manage"]
Category = str
EMAIL = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
SLUG = r"^[a-z0-9]+(-[a-z0-9]+)*$"


class In(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class Page(BaseModel):
    items: list[Any]
    next_cursor: str | None = None


class Organisation(BaseModel):
    id: UUID
    name: str
    slug: str
    role: Role
    verify_show_name: bool = True


class MeOut(BaseModel):
    principal: Literal["user", "api_key"]
    user_id: UUID | None = None
    email: str | None = None
    organisations: list[Organisation] = []
    scopes: list[Scope] = []


class OrganisationCreate(In):
    name: str = Field(min_length=2, max_length=100)
    slug: str = Field(min_length=3, max_length=64, pattern=SLUG)


class OrganisationUpdate(In):
    name: str | None = Field(None, min_length=2, max_length=100)
    verify_show_name: bool | None = None


class Member(BaseModel):
    user_id: UUID
    email: str
    full_name: str | None = None
    role: Role


class InviteCreate(In):
    email: str = Field(max_length=320, pattern=EMAIL)
    role: Literal["admin", "editor", "viewer"]


class InviteOut(BaseModel):
    id: UUID
    email: str
    role: Role
    expires_at: datetime
    accept_url: str


class InviteAccept(In):
    token: str = Field(min_length=20, max_length=200)


class MemberUpdate(In):
    role: Role


class ApiKeyCreate(In):
    name: str = Field(min_length=1, max_length=100)
    scopes: list[Scope] = Field(min_length=1)
    expires_at: datetime | None = None


class ApiKeyOut(BaseModel):
    id: UUID
    name: str
    prefix: str
    scopes: list[Scope]
    expires_at: datetime | None = None
    revoked_at: datetime | None = None
    last_used_at: datetime | None = None


class ApiKeyCreated(ApiKeyOut):
    key: str  # returned once, never stored


class EventCreate(In):
    name: str = Field(min_length=2, max_length=200)
    description: str | None = Field(None, max_length=2000)
    starts_on: date
    ends_on: date | None = None
    issuer_name: str = Field(min_length=2, max_length=100)
    issuer_title: str | None = Field(None, max_length=100)

    @model_validator(mode="after")
    def dates(self):
        if self.ends_on and self.ends_on < self.starts_on:
            raise ValueError("ends_on must not be before starts_on")
        return self


class EventUpdate(In):
    name: str | None = Field(None, min_length=2, max_length=200)
    description: str | None = None
    starts_on: date | None = None
    ends_on: date | None = None
    issuer_name: str | None = None
    issuer_title: str | None = None
    status: Literal["draft", "active", "archived"] | None = None


class EventOut(EventCreate):
    model_config = ConfigDict(extra="ignore")
    id: UUID
    status: Literal["draft", "active", "archived"]


FieldKey = Literal["recipient_name", "event_name", "organisation_name", "rank", "issue_date",
                   "certificate_number", "verification_url", "qr_code", "project_title",
                   "project_summary", "tech_stack", "project_url", "institution"]


class LayoutField(In):
    """Percentages of page size. (x, y) is the TOP-LEFT of the box."""
    key: FieldKey
    x: float = Field(ge=0, le=100)
    y: float = Field(ge=0, le=100)
    width: float = Field(gt=0, le=100)
    height: float = Field(gt=0, le=100)
    font_family: str = "Inter"
    font_size: float = Field(3.0, gt=0.5, le=20, description="max size, % of page height; shrinks to fit")
    font_weight: Literal[400, 700] = 400
    italic: bool = False
    color: str = Field("#1f2937", pattern=r"^#[0-9a-fA-F]{6}$")
    align: Literal["left", "center", "right"] = "center"

    @model_validator(mode="after")
    def inside_page(self):
        if self.x + self.width > 100.001 or self.y + self.height > 100.001:
            raise ValueError(f"{self.key} extends outside the page")
        return self


class Layout(In):
    schema_version: Literal[1] = 1
    fields: list[LayoutField] = Field(min_length=1, max_length=30)

    @model_validator(mode="after")
    def required_and_unique(self):
        keys = [f.key for f in self.fields]
        if len(keys) != len(set(keys)):
            raise ValueError("each field key may appear once")
        if "recipient_name" not in keys or "qr_code" not in keys:
            raise ValueError("layout needs recipient_name and qr_code")
        return self


class UploadRequest(In):
    content_type: Literal["image/png", "image/jpeg"]
    size_bytes: int = Field(gt=0, le=10_485_760)


class UploadOut(BaseModel):
    upload_url: str
    path: str


class TemplateCreate(In):
    name: str = Field(min_length=1, max_length=100)
    event_id: UUID | None = None


class VersionCreate(In):
    background_path: str
    layout: Layout
    base_version: int = Field(ge=0, description="current_version the editor loaded; 409 if stale")


class VersionOut(BaseModel):
    id: UUID
    version: int
    width_px: int
    height_px: int
    layout: Layout
    background_url: str


class TemplateOut(BaseModel):
    id: UUID
    name: str
    event_id: UUID | None = None
    current_version: int
    latest: VersionOut | None = None


class BatchCreate(In):
    event_id: UUID
    name: str = Field(min_length=1, max_length=100)


class TemplateMapping(In):
    mapping: dict[str, UUID] = Field(min_length=1, description="category -> template_version_id")


class BatchOut(BaseModel):
    id: UUID
    event_id: UUID
    name: str
    status: Literal["draft", "review", "approved", "generating", "completed",
                    "partially_completed", "failed", "cancelled"]
    counts: dict[str, int] = {}
    mapping: dict[str, UUID] = {}


class ProjectIn(In):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = Field(None, max_length=4000)
    tech_stack: list[str] = Field(default_factory=list, max_length=20)
    repo_url: HttpUrl | None = None
    submission_url: HttpUrl | None = None


class ParticipantIn(In):
    external_id: str = Field(min_length=1, max_length=200)
    row_number: int | None = None
    name: str = Field("", max_length=200)
    email: str | None = Field(None, max_length=320)
    institution: str | None = Field(None, max_length=200)
    category: str = Field("participant", pattern=r"^[a-z0-9_]{1,40}$")
    rank: str | None = Field(None, max_length=100)
    track: str | None = Field(None, max_length=100)
    project: ProjectIn | None = None


class ParticipantImport(In):
    participants: list[ParticipantIn] = Field(min_length=1, max_length=1000)


class Issue(BaseModel):
    field: str
    code: str
    severity: Literal["error", "warning"]
    message: str


class ParticipantOut(BaseModel):
    id: UUID
    external_id: str
    name: str
    email: str | None = None
    category: str
    rank: str | None = None
    status: Literal["valid", "warning", "invalid", "excluded"]
    issues: list[Issue] = []


class ParticipantUpdate(In):
    name: str | None = Field(None, max_length=200)
    email: str | None = None
    category: str | None = None
    rank: str | None = None
    institution: str | None = None
    excluded: bool | None = None


class ImportOut(BaseModel):
    received: int
    created: int
    updated: int
    counts: dict[str, int]


class SummaryOut(BaseModel):
    participant_id: UUID
    summary: str | None = None
    status: Literal["none", "pending_review", "approved", "rejected"]
    model: str | None = None


class SummaryRequest(In):
    participant_ids: list[UUID] = Field(min_length=1, max_length=200)


class SummaryReview(In):
    decision: Literal["approve", "reject"]
    summary: str | None = Field(None, max_length=400)


class JobAccepted(BaseModel):
    job_id: UUID
    batch_id: UUID | None = None
    status: Literal["queued"] = "queued"
    total: int
    status_url: str


class JobOut(BaseModel):
    id: UUID
    kind: Literal["generate", "export", "email", "summarise"]
    status: Literal["queued", "running", "completed", "partially_completed", "failed", "cancelled"]
    total: int
    succeeded: int
    failed: int
    error: str | None = None


class BulkIssue(In):
    """One-call integration path: creates the batch, imports, approves and queues."""
    event_id: UUID
    name: str = Field(min_length=1, max_length=100)
    mapping: dict[str, UUID] = Field(min_length=1)
    recipients: list[ParticipantIn] = Field(min_length=1, max_length=1000)


class SingleIssue(In):
    event_id: UUID
    template_version_id: UUID
    recipient: ParticipantIn


class CertificateOut(BaseModel):
    id: UUID
    number: str
    batch_id: UUID
    recipient_name: str
    category: str
    status: Literal["pending", "issued", "failed", "revoked"]
    issued_at: datetime | None = None
    revoked_at: datetime | None = None
    verification_url: str
    error_code: str | None = None


class DownloadOut(BaseModel):
    url: str
    expires_at: datetime


class RevokeIn(In):
    reason: str = Field(min_length=3, max_length=500)


class ReissueIn(In):
    reason: str = Field(min_length=3, max_length=500)
    name: str | None = Field(None, min_length=1, max_length=200)
    rank: str | None = None


class ExportIn(In):
    format: Literal["pdf_zip", "combined_pdf"] = "pdf_zip"


class EmailIn(In):
    certificate_ids: list[UUID] | None = Field(None, max_length=1000, description="omit = all issued, not yet sent")


class VerifyOut(BaseModel):
    status: Literal["valid", "revoked"]
    certificate_number: str
    organisation: str
    event_name: str
    issuer_name: str
    issuer_title: str | None = None
    event_date: date
    issued_at: datetime
    revoked_at: datetime | None = None
    recipient_name: str | None = None
    category: str
    rank: str | None = None
    project: dict[str, Any] | None = None


WebhookEvent = Literal["job.completed", "certificate.issued", "certificate.revoked"]


class WebhookCreate(In):
    url: HttpUrl
    events: list[WebhookEvent] = Field(min_length=1)


class WebhookOut(BaseModel):
    id: UUID
    url: str
    events: list[WebhookEvent]
    active: bool


class WebhookCreated(WebhookOut):
    secret: str  # returned once


class DeliveryOut(BaseModel):
    id: UUID
    event_type: str
    status: Literal["pending", "sending", "delivered", "failed"]
    attempts: int
    response_code: int | None = None


class UsageOut(BaseModel):
    period: str
    certificates_issued: int
    certificates_revoked: int
    by_category: dict[str, int]


class Empty(BaseModel):
    pass
