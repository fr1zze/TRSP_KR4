from alembic import op
import sqlalchemy as sa

# уникальные id
revision = '001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'products',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('name', sa.String(), nullable=False)
    )


def downgrade():
    op.drop_table('products')