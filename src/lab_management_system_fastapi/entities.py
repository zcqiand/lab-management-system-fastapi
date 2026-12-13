import datetime

from sqlalchemy import (
    BigInteger,
    Boolean,
    Column,
    DateTime,
    ForeignKeyConstraint,
    Index,
    Integer,
    PrimaryKeyConstraint,
    Table,
    Text,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class DrizzleMigrations(Base):
    __tablename__ = "__drizzle_migrations"
    __table_args__ = (PrimaryKeyConstraint("id", name="__drizzle_migrations_pkey"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hash: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[int | None] = mapped_column(BigInteger)


class InspectionReportNames(Base):
    __tablename__ = "inspection_report_names"
    __table_args__ = (PrimaryKeyConstraint("code", name="inspection_report_names_pkey"),)

    code: Mapped[str] = mapped_column(Text, primary_key=True)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    sort_order: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    created_at: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("''::text"))
    updated_at: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("''::text"))
    full_name: Mapped[str | None] = mapped_column(Text)
    template_path: Mapped[str | None] = mapped_column(Text)
    summary_name: Mapped[str | None] = mapped_column(Text)
    ext_fields: Mapped[object | None] = mapped_column(JSONB)
    description: Mapped[str | None] = mapped_column(Text)

    # REQ-2026-044 批②（ADR-0061）：M06/M04 域实体摘除，InspectionReportNames 保留
    # = receipts_category_fk 父行 + summary 材料映射窄读；关系面只剩 sample_receipts
    # （其余 junction/码表 relationship 随对应实体退役删除，DB 表与 FK 仍由 rules 承接）。
    sample_receipts: Mapped[list["SampleReceipts"]] = relationship(
        "SampleReceipts", back_populates="inspection_report_names"
    )


class Contracts(Base):
    __tablename__ = "contracts"
    __table_args__ = (
        ForeignKeyConstraint(
            ["inspection_specialty_code"],
            ["inspection_specialties.code"],
            ondelete="SET NULL",
            name="contracts_specialty_fk",
        ),
        PrimaryKeyConstraint("id", name="contracts_pkey"),
        Index("idx_contracts_tenant", "tenant_id"),
        Index("idx_contracts_tenant_code", "tenant_id", "contract_code", unique=True),
    )

    id: Mapped[str] = mapped_column(Text, primary_key=True)
    contract_code: Mapped[str] = mapped_column(Text, nullable=False)
    client_unit: Mapped[str] = mapped_column(Text, nullable=False)
    project_name: Mapped[str] = mapped_column(Text, nullable=False)
    construction_unit: Mapped[str] = mapped_column(Text, nullable=False)
    witness_unit: Mapped[str] = mapped_column(Text, nullable=False)
    witness: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("'active'::text"))
    created_at: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("''::text"))
    updated_at: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("''::text"))
    tenant_id: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("''::text"))
    project_location: Mapped[str | None] = mapped_column(Text)
    inspection_specialty_code: Mapped[str | None] = mapped_column(Text)
    building_unit: Mapped[str | None] = mapped_column(Text)
    supervisor_unit: Mapped[str | None] = mapped_column(Text)
    inspection_person: Mapped[str | None] = mapped_column(Text)
    inspection_phone: Mapped[str | None] = mapped_column(Text)
    witness_phone: Mapped[str | None] = mapped_column(Text)
    contact_person: Mapped[str | None] = mapped_column(Text)
    contact_phone: Mapped[str | None] = mapped_column(Text)
    entrusted_date: Mapped[str | None] = mapped_column(Text)

    sample_receipts: Mapped[list["SampleReceipts"]] = relationship(
        "SampleReceipts", back_populates="contract"
    )


class SampleReceipts(Base):
    __tablename__ = "sample_receipts"
    __table_args__ = (
        ForeignKeyConstraint(
            ["category_code"],
            ["inspection_report_names.code"],
            ondelete="RESTRICT",
            name="receipts_category_fk",
        ),
        ForeignKeyConstraint(
            ["contract_id"],
            ["contracts.id"],
            ondelete="RESTRICT",
            name="sample_receipts_contract_fk",
        ),
        PrimaryKeyConstraint("id", name="sample_receipts_pkey"),
        Index("idx_receipts_tenant", "tenant_id"),
        Index("idx_receipts_tenant_commission", "tenant_id", "commission_code", unique=True),
        Index("idx_sample_receipts_category", "category_code"),
        Index("idx_sample_receipts_contract", "contract_id"),
        Index("idx_sample_receipts_flow_status", "flow_status"),
    )

    id: Mapped[str] = mapped_column(Text, primary_key=True)
    contract_id: Mapped[str] = mapped_column(Text, nullable=False)
    commission_code: Mapped[str] = mapped_column(Text, nullable=False)
    commission_date: Mapped[str] = mapped_column(Text, nullable=False)
    category_code: Mapped[str] = mapped_column(Text, nullable=False)
    received_by: Mapped[str] = mapped_column(Text, nullable=False)
    sample_source: Mapped[str] = mapped_column(Text, nullable=False)
    test_category: Mapped[str] = mapped_column(Text, nullable=False)
    flow_status: Mapped[str] = mapped_column(
        Text, nullable=False, server_default=text("'receiving'::text")
    )
    flow_history: Mapped[object] = mapped_column(
        JSONB, nullable=False, server_default=text("'[]'::jsonb")
    )
    created_at: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("''::text"))
    updated_at: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("''::text"))
    tenant_id: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("''::text"))
    commission_register_code: Mapped[str | None] = mapped_column(Text)
    commission_register_date: Mapped[str | None] = mapped_column(Text)
    project_name: Mapped[str | None] = mapped_column(Text)
    client_unit: Mapped[str | None] = mapped_column(Text)
    building_unit: Mapped[str | None] = mapped_column(Text)
    supervisor_unit: Mapped[str | None] = mapped_column(Text)
    construction_unit: Mapped[str | None] = mapped_column(Text)
    witness_unit: Mapped[str | None] = mapped_column(Text)
    sampling_location: Mapped[str | None] = mapped_column(Text)
    witness: Mapped[str | None] = mapped_column(Text)
    witness_phone: Mapped[str | None] = mapped_column(Text)
    inspector: Mapped[str | None] = mapped_column(Text)
    inspector_phone: Mapped[str | None] = mapped_column(Text)
    test_environment: Mapped[str | None] = mapped_column(Text)
    main_equipment: Mapped[str | None] = mapped_column(Text)
    test_operator: Mapped[str | None] = mapped_column(Text)
    test_start_date: Mapped[str | None] = mapped_column(Text)
    test_end_date: Mapped[str | None] = mapped_column(Text)
    original_record_no: Mapped[str | None] = mapped_column(Text)
    remark: Mapped[str | None] = mapped_column(Text)
    judgment_basis: Mapped[object | None] = mapped_column(JSONB)
    testing_basis: Mapped[object | None] = mapped_column(JSONB)
    test_parameters: Mapped[object | None] = mapped_column(JSONB)
    last_submitted_by: Mapped[str | None] = mapped_column(Text)
    assignee_id: Mapped[str | None] = mapped_column(Text)
    assignee_name: Mapped[str | None] = mapped_column(Text)
    planned_test_date: Mapped[str | None] = mapped_column(Text)
    report_code: Mapped[str | None] = mapped_column(Text)
    report_date: Mapped[str | None] = mapped_column(Text)
    conclusion: Mapped[str | None] = mapped_column(Text)
    result: Mapped[str | None] = mapped_column(Text)
    issued_at: Mapped[datetime.datetime | None] = mapped_column(DateTime(True))

    inspection_report_names: Mapped["InspectionReportNames"] = relationship(
        "InspectionReportNames", back_populates="sample_receipts"
    )
    contract: Mapped["Contracts"] = relationship("Contracts", back_populates="sample_receipts")
    samples: Mapped[list["Samples"]] = relationship("Samples", back_populates="receipt")


class Samples(Base):
    __tablename__ = "samples"
    __table_args__ = (
        ForeignKeyConstraint(
            ["receipt_id"], ["sample_receipts.id"], ondelete="CASCADE", name="samples_receipt_fk"
        ),
        PrimaryKeyConstraint("id", name="samples_pkey"),
        Index("idx_samples_receipt", "receipt_id"),
        Index("idx_samples_tenant", "tenant_id"),
    )

    id: Mapped[str] = mapped_column(Text, primary_key=True)
    receipt_id: Mapped[str] = mapped_column(Text, nullable=False)
    sample_code: Mapped[str] = mapped_column(Text, nullable=False)
    ext: Mapped[object] = mapped_column(JSONB, nullable=False, server_default=text("'{}'::jsonb"))
    created_at: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("''::text"))
    updated_at: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("''::text"))
    tenant_id: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("''::text"))
    sample_name: Mapped[str | None] = mapped_column(Text)
    model: Mapped[str | None] = mapped_column(Text)
    specification: Mapped[str | None] = mapped_column(Text)
    grade: Mapped[str | None] = mapped_column(Text)
    brand: Mapped[str | None] = mapped_column(Text)
    manufacturer: Mapped[str | None] = mapped_column(Text)
    structural_part: Mapped[str | None] = mapped_column(Text)
    represent_quantity: Mapped[str | None] = mapped_column(Text)
    sample_quantity: Mapped[str | None] = mapped_column(Text)
    batch_number: Mapped[str | None] = mapped_column(Text)
    supply_unit: Mapped[str | None] = mapped_column(Text)
    arrival_date: Mapped[str | None] = mapped_column(Text)
    sampling_date: Mapped[str | None] = mapped_column(Text)
    remark: Mapped[str | None] = mapped_column(Text)

    receipt: Mapped["SampleReceipts"] = relationship("SampleReceipts", back_populates="samples")


class TestRecords(Base):
    __tablename__ = "test_records"
    __table_args__ = (
        ForeignKeyConstraint(
            ["parameter_code"],
            ["inspection_parameters.code"],
            ondelete="RESTRICT",
            name="testrec_param_fk",
        ),
        ForeignKeyConstraint(
            ["sample_id"], ["samples.id"], ondelete="CASCADE", name="test_records_sample_fk"
        ),
        ForeignKeyConstraint(
            ["standard_code"],
            ["inspection_standards.code"],
            ondelete="SET NULL",
            name="testrec_standard_fk",
        ),
        PrimaryKeyConstraint("id", name="test_records_pkey"),
        Index("idx_test_records_sample", "sample_id"),
        Index("idx_test_records_tenant", "tenant_id"),
    )

    id: Mapped[str] = mapped_column(Text, primary_key=True)
    sample_id: Mapped[str] = mapped_column(Text, nullable=False)
    parameter_code: Mapped[str] = mapped_column(Text, nullable=False)
    ext: Mapped[object] = mapped_column(JSONB, nullable=False, server_default=text("'{}'::jsonb"))
    requirement: Mapped[str] = mapped_column(Text, nullable=False)
    result: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("''::text"))
    updated_at: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("''::text"))
    tenant_id: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("''::text"))
    standard_code: Mapped[str | None] = mapped_column(Text)
    verdict: Mapped[str | None] = mapped_column(Text)


# ---------------------------------------------------------------------------
# 批②（REQ-2026-044 / ADR-0061）：M06/M04 API 面已摘除，但其 DB 表仍在
# （DB-First：表与约束是真相）。三张被 B3 保留表 FK 引用的父表以裸 Table 镜像
# （无 ORM 类、无 API 面，仅供 scratch create_all 建表 + raw INSERT 父行），
# 列形状对照 drizzle src/db/schema.ts。
# ---------------------------------------------------------------------------
_inspection_specialties = Table(
    "inspection_specialties",
    Base.metadata,
    Column("code", Text, primary_key=True),
    Column("official_no", Text, nullable=False),
    Column("name", Text, nullable=False),
    Column("is_official", Boolean, nullable=False, server_default=text("true")),
    Column("enabled", Boolean, nullable=False, server_default=text("true")),
    Column("sort_order", Integer, nullable=False, server_default=text("0")),
    Column("created_at", Text, nullable=False, server_default=text("''::text")),
    Column("updated_at", Text, nullable=False, server_default=text("''::text")),
)

_inspection_parameters = Table(
    "inspection_parameters",
    Base.metadata,
    Column("code", Text, primary_key=True),
    Column("name", Text, nullable=False),
    Column("unit", Text),
    Column("source_type", Text, nullable=False, server_default=text("'official'::text")),
    Column("sort_order", Integer, nullable=False, server_default=text("0")),
    Column("created_at", Text, nullable=False, server_default=text("''::text")),
    Column("updated_at", Text, nullable=False, server_default=text("''::text")),
)

_inspection_standards = Table(
    "inspection_standards",
    Base.metadata,
    Column("code", Text, primary_key=True),
    Column("name", Text, nullable=False),
    Column("version", Text),
    Column("status", Text, nullable=False, server_default=text("'active'::text")),
    Column("source_document_id", Text),
    Column("source_hash", Text),
    Column("sort_order", Integer, nullable=False, server_default=text("0")),
    Column("created_at", Text, nullable=False, server_default=text("''::text")),
    Column("updated_at", Text, nullable=False, server_default=text("''::text")),
)
