"""Initial migration

Revision ID: 001
Revises: 
Create Date: 2024-01-01 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = '001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Create accounts table
    op.create_table('accounts',
        sa.Column('id', sa.String(36), nullable=False),
        sa.Column('name', sa.String(255), nullable=False),
        sa.Column('domain', sa.String(255), nullable=False),
        sa.Column('is_active', sa.Boolean(), nullable=False, default=True),
        sa.Column('settings', sa.JSON(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('domain')
    )
    op.create_index(op.f('ix_accounts_id'), 'accounts', ['id'], unique=False)

    # Create users table
    op.create_table('users',
        sa.Column('id', sa.String(36), nullable=False),
        sa.Column('account_id', sa.String(36), nullable=False),
        sa.Column('email', sa.String(255), nullable=False),
        sa.Column('name', sa.String(255), nullable=False),
        sa.Column('hashed_password', sa.String(255), nullable=False),
        sa.Column('role', sa.String(50), nullable=False, default='user'),
        sa.Column('is_active', sa.Boolean(), nullable=False, default=True),
        sa.Column('is_verified', sa.Boolean(), nullable=False, default=False),
        sa.Column('mfa_enabled', sa.Boolean(), nullable=False, default=False),
        sa.Column('mfa_secret', sa.String(255), nullable=True),
        sa.Column('last_login', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['account_id'], ['accounts.id'], ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email')
    )
    op.create_index(op.f('ix_users_id'), 'users', ['id'], unique=False)

    # Create facilities table
    op.create_table('facilities',
        sa.Column('id', sa.String(36), nullable=False),
        sa.Column('name', sa.String(255), nullable=False),
        sa.Column('address', sa.Text(), nullable=False),
        sa.Column('latitude', sa.Float(), nullable=False),
        sa.Column('longitude', sa.Float(), nullable=False),
        sa.Column('facility_type', sa.String(50), nullable=False),
        sa.Column('is_active', sa.Boolean(), nullable=False, default=True),
        sa.Column('operating_hours', sa.Text(), nullable=True),
        sa.Column('capacity', sa.Float(), nullable=True),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_facilities_id'), 'facilities', ['id'], unique=False)

    # Create vehicles table
    op.create_table('vehicles',
        sa.Column('id', sa.String(36), nullable=False),
        sa.Column('vehicle_number', sa.String(50), nullable=False),
        sa.Column('vehicle_type', sa.String(50), nullable=False),
        sa.Column('make', sa.String(100), nullable=True),
        sa.Column('model', sa.String(100), nullable=True),
        sa.Column('year', sa.Integer(), nullable=True),
        sa.Column('license_plate', sa.String(20), nullable=True),
        sa.Column('capacity_kg', sa.Float(), nullable=True),
        sa.Column('capacity_cbm', sa.Float(), nullable=True),
        sa.Column('fuel_type', sa.String(20), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=False, default=True),
        sa.Column('current_location_lat', sa.Float(), nullable=True),
        sa.Column('current_location_lon', sa.Float(), nullable=True),
        sa.Column('last_location_update', sa.DateTime(), nullable=True),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('vehicle_number')
    )
    op.create_index(op.f('ix_vehicles_id'), 'vehicles', ['id'], unique=False)

    # Create drivers table
    op.create_table('drivers',
        sa.Column('id', sa.String(36), nullable=False),
        sa.Column('driver_number', sa.String(50), nullable=False),
        sa.Column('first_name', sa.String(100), nullable=False),
        sa.Column('last_name', sa.String(100), nullable=False),
        sa.Column('email', sa.String(255), nullable=True),
        sa.Column('phone', sa.String(20), nullable=True),
        sa.Column('license_number', sa.String(50), nullable=True),
        sa.Column('license_expiry', sa.Date(), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=False, default=True),
        sa.Column('current_location_lat', sa.String(50), nullable=True),
        sa.Column('current_location_lon', sa.String(50), nullable=True),
        sa.Column('last_location_update', sa.DateTime(), nullable=True),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('driver_number')
    )
    op.create_index(op.f('ix_drivers_id'), 'drivers', ['id'], unique=False)

    # Create routes table
    op.create_table('routes',
        sa.Column('id', sa.String(36), nullable=False),
        sa.Column('vehicle_id', sa.String(36), nullable=True),
        sa.Column('driver_id', sa.String(36), nullable=True),
        sa.Column('assigned_user', sa.String(36), nullable=True),
        sa.Column('status', sa.Enum('PLANNED', 'IN_PROGRESS', 'COMPLETED', 'CANCELLED', name='routestatus'), nullable=False),
        sa.Column('total_distance_km', sa.Float(), nullable=False),
        sa.Column('total_cost', sa.Float(), nullable=False),
        sa.Column('estimated_duration_hours', sa.Float(), nullable=False),
        sa.Column('optimization_score', sa.Float(), nullable=False),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['driver_id'], ['drivers.id'], ),
        sa.ForeignKeyConstraint(['vehicle_id'], ['vehicles.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_routes_id'), 'routes', ['id'], unique=False)

    # Create shipments table
    op.create_table('shipments',
        sa.Column('id', sa.String(36), nullable=False),
        sa.Column('account_id', sa.String(36), nullable=False),
        sa.Column('origin_id', sa.String(36), nullable=False),
        sa.Column('destination_id', sa.String(36), nullable=False),
        sa.Column('created_by', sa.String(36), nullable=False),
        sa.Column('service_level', sa.Enum('STANDARD', 'EXPRESS', 'PREMIUM', name='servicelevel'), nullable=False),
        sa.Column('weight_kg', sa.Float(), nullable=False),
        sa.Column('volume_cbm', sa.Float(), nullable=True),
        sa.Column('hazmat_flag', sa.Boolean(), nullable=False, default=False),
        sa.Column('temperature_controlled', sa.Boolean(), nullable=False, default=False),
        sa.Column('fragile', sa.Boolean(), nullable=False, default=False),
        sa.Column('promised_at', sa.DateTime(), nullable=False),
        sa.Column('actual_delivery_at', sa.DateTime(), nullable=True),
        sa.Column('status', sa.Enum('PENDING', 'CONFIRMED', 'PICKED_UP', 'IN_TRANSIT', 'OUT_FOR_DELIVERY', 'DELIVERED', 'CANCELLED', 'EXCEPTION', name='shipmentstatus'), nullable=False, default='PENDING'),
        sa.Column('current_location_lat', sa.Float(), nullable=True),
        sa.Column('current_location_lon', sa.Float(), nullable=True),
        sa.Column('current_location_updated_at', sa.DateTime(), nullable=True),
        sa.Column('route_id', sa.String(36), nullable=True),
        sa.Column('vehicle_id', sa.String(36), nullable=True),
        sa.Column('driver_id', sa.String(36), nullable=True),
        sa.Column('tracking_number', sa.String(50), nullable=False),
        sa.Column('reference_number', sa.String(50), nullable=True),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['account_id'], ['accounts.id'], ),
        sa.ForeignKeyConstraint(['created_by'], ['users.id'], ),
        sa.ForeignKeyConstraint(['destination_id'], ['facilities.id'], ),
        sa.ForeignKeyConstraint(['driver_id'], ['drivers.id'], ),
        sa.ForeignKeyConstraint(['origin_id'], ['facilities.id'], ),
        sa.ForeignKeyConstraint(['route_id'], ['routes.id'], ),
        sa.ForeignKeyConstraint(['vehicle_id'], ['vehicles.id'], ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('tracking_number')
    )
    op.create_index(op.f('ix_shipments_id'), 'shipments', ['id'], unique=False)

    # Create tenders table
    op.create_table('tenders',
        sa.Column('id', sa.String(36), nullable=False),
        sa.Column('tender_number', sa.String(50), nullable=False),
        sa.Column('title', sa.String(255), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('origin_location', sa.String(255), nullable=False),
        sa.Column('destination_location', sa.String(255), nullable=False),
        sa.Column('weight_kg', sa.Float(), nullable=True),
        sa.Column('volume_cbm', sa.Float(), nullable=True),
        sa.Column('service_level', sa.String(50), nullable=False),
        sa.Column('budget_range_min', sa.Float(), nullable=True),
        sa.Column('budget_range_max', sa.Float(), nullable=True),
        sa.Column('pickup_date', sa.DateTime(), nullable=False),
        sa.Column('delivery_date', sa.DateTime(), nullable=False),
        sa.Column('status', sa.Enum('DRAFT', 'PUBLISHED', 'CLOSED', 'AWARDED', 'CANCELLED', name='tenderstatus'), nullable=False, default='DRAFT'),
        sa.Column('published_at', sa.DateTime(), nullable=True),
        sa.Column('closed_at', sa.DateTime(), nullable=True),
        sa.Column('awarded_to', sa.String(36), nullable=True),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('tender_number')
    )
    op.create_index(op.f('ix_tenders_id'), 'tenders', ['id'], unique=False)

    # Create tender_responses table
    op.create_table('tender_responses',
        sa.Column('id', sa.String(36), nullable=False),
        sa.Column('tender_id', sa.String(36), nullable=False),
        sa.Column('carrier_id', sa.String(36), nullable=False),
        sa.Column('bid_amount', sa.Float(), nullable=False),
        sa.Column('proposed_pickup_date', sa.DateTime(), nullable=True),
        sa.Column('proposed_delivery_date', sa.DateTime(), nullable=True),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('is_selected', sa.Boolean(), nullable=False, default=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['tender_id'], ['tenders.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_tender_responses_id'), 'tender_responses', ['id'], unique=False)

    # Create events table
    op.create_table('events',
        sa.Column('id', sa.String(36), nullable=False),
        sa.Column('event_type', sa.Enum('SHIPMENT_CREATED', 'SHIPMENT_PICKED_UP', 'SHIPMENT_IN_TRANSIT', 'SHIPMENT_DELIVERED', 'SHIPMENT_DELAYED', 'ROUTE_OPTIMIZED', 'TENDER_PUBLISHED', 'TENDER_AWARDED', 'EXCEPTION_RAISED', 'EXCEPTION_RESOLVED', name='eventtype'), nullable=False),
        sa.Column('entity_type', sa.String(50), nullable=False),
        sa.Column('entity_id', sa.String(36), nullable=False),
        sa.Column('user_id', sa.String(36), nullable=True),
        sa.Column('title', sa.String(255), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('metadata', sa.JSON(), nullable=True),
        sa.Column('severity', sa.String(20), nullable=False, default='info'),
        sa.Column('is_resolved', sa.String(10), nullable=False, default=False),
        sa.Column('resolved_at', sa.DateTime(), nullable=True),
        sa.Column('resolved_by', sa.String(36), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_events_id'), 'events', ['id'], unique=False)

    # Create embeddings table (requires pgvector extension)
    op.create_table('embeddings',
        sa.Column('id', sa.String(36), nullable=False),
        sa.Column('entity_type', sa.String(50), nullable=False),
        sa.Column('entity_id', sa.String(36), nullable=False),
        sa.Column('embedding_type', sa.String(50), nullable=False),
        sa.Column('vector', postgresql.VECTOR(1536), nullable=False),
        sa.Column('metadata', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_embeddings_id'), 'embeddings', ['id'], unique=False)


def downgrade() -> None:
    # Drop tables in reverse order
    op.drop_index(op.f('ix_embeddings_id'), table_name='embeddings')
    op.drop_table('embeddings')
    
    op.drop_index(op.f('ix_events_id'), table_name='events')
    op.drop_table('events')
    
    op.drop_index(op.f('ix_tender_responses_id'), table_name='tender_responses')
    op.drop_table('tender_responses')
    
    op.drop_index(op.f('ix_tenders_id'), table_name='tenders')
    op.drop_table('tenders')
    
    op.drop_index(op.f('ix_shipments_id'), table_name='shipments')
    op.drop_table('shipments')
    
    op.drop_index(op.f('ix_routes_id'), table_name='routes')
    op.drop_table('routes')
    
    op.drop_index(op.f('ix_drivers_id'), table_name='drivers')
    op.drop_table('drivers')
    
    op.drop_index(op.f('ix_vehicles_id'), table_name='vehicles')
    op.drop_table('vehicles')
    
    op.drop_index(op.f('ix_facilities_id'), table_name='facilities')
    op.drop_table('facilities')
    
    op.drop_index(op.f('ix_users_id'), table_name='users')
    op.drop_table('users')
    
    op.drop_index(op.f('ix_accounts_id'), table_name='accounts')
    op.drop_table('accounts')
    
    # Drop enums
    sa.Enum(name='eventtype').drop(op.get_bind())
    sa.Enum(name='tenderstatus').drop(op.get_bind())
    sa.Enum(name='shipmentstatus').drop(op.get_bind())
    sa.Enum(name='servicelevel').drop(op.get_bind())
    sa.Enum(name='routestatus').drop(op.get_bind())
