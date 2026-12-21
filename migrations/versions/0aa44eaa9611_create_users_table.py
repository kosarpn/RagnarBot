
"""Add advisor and student onboarding schema.

Revision ID: 0aa44eaa9611
Revises: 3328f4bf8db8
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0aa44eaa9611"
down_revision: str | Sequence[str] | None = "3328f4bf8db8"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # Convert the old PostgreSQL ENUM to VARCHAR.
    op.alter_column(
        "users",
        "role",
        existing_type=sa.Enum(
            "consultant",
            "student",
            name="user_role",
        ),
        type_=sa.String(length=20),
        existing_nullable=False,
        postgresql_using="role::text",
    )

    # Rename the old consultant role.
    op.execute(
        "UPDATE users SET role = 'advisor' WHERE role = 'consultant'"
    )

    # Add the new role constraint.
    op.create_check_constraint(
        "ck_users_valid_user_role",
        "users",
        "role IN ('admin', 'advisor', 'student')",
    )

    # Remove the old PostgreSQL ENUM type.
    sa.Enum(
        "consultant",
        "student",
        name="user_role",
    ).drop(op.get_bind(), checkfirst=True)

    # Advisor profiles.
    op.create_table(
        "advisor_profiles",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("display_name", sa.String(length=150), nullable=True),
        sa.Column("bio", sa.String(length=500), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name="fk_advisor_profiles_user_id_users",
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_advisor_profiles"),
        sa.UniqueConstraint(
            "user_id",
            name="uq_advisor_profiles_user_id",
        ),
    )

    # Student profiles.
    op.create_table(
        "student_profiles",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("advisor_id", sa.Integer(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["advisor_id"],
            ["advisor_profiles.id"],
            name="fk_student_profiles_advisor_id_advisor_profiles",
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name="fk_student_profiles_user_id_users",
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_student_profiles"),
        sa.UniqueConstraint(
            "user_id",
            name="uq_student_profiles_user_id",
        ),
    )

    op.create_index(
        "ix_student_profiles_advisor_id",
        "student_profiles",
        ["advisor_id"],
    )

    # Advisor invitations.
    op.create_table(
        "advisor_invites",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("advisor_id", sa.Integer(), nullable=False),
        sa.Column("token_hash", sa.String(length=64), nullable=False),
        sa.Column(
            "is_active",
            sa.Boolean(),
            server_default=sa.text("true"),
            nullable=False,
        ),
        sa.Column(
            "expires_at",
            sa.DateTime(timezone=True),
            nullable=True,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["advisor_id"],
            ["advisor_profiles.id"],
            name="fk_advisor_invites_advisor_id_advisor_profiles",
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_advisor_invites"),
        sa.UniqueConstraint(
            "token_hash",
            name="uq_advisor_invites_token_hash",
        ),
    )

    op.create_index(
        "ix_advisor_invites_advisor_id",
        "advisor_invites",
        ["advisor_id"],
    )


def downgrade() -> None:
    # Do not silently lose administrator accounts.
    admin_count = op.get_bind().execute(
        sa.text("SELECT COUNT(*) FROM users WHERE role = 'admin'")
    ).scalar_one()

    if admin_count:
        raise RuntimeError(
            "Cannot downgrade: admin users exist. "
            "Remove or migrate admin users before downgrading."
        )

    op.drop_index(
        "ix_advisor_invites_advisor_id",
        table_name="advisor_invites",
    )
    op.drop_table("advisor_invites")

    op.drop_index(
        "ix_student_profiles_advisor_id",
        table_name="student_profiles",
    )
    op.drop_table("student_profiles")
    op.drop_table("advisor_profiles")
    op.drop_constraint(
        "ck_users_valid_user_role",
        "users",
        type_="check",
    )

    op.execute(
        "UPDATE users SET role = 'consultant' WHERE role = 'advisor'"
    )

    old_role_enum = sa.Enum(
        "consultant",
        "student",
        name="user_role",
    )
    old_role_enum.create(op.get_bind(), checkfirst=True)

    op.alter_column(
        "users",
        "role",
        existing_type=sa.String(length=20),
        type_=old_role_enum,
        existing_nullable=False,
        postgresql_using="role::user_role",
    )
