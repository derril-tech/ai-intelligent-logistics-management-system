-- Initialize FreightPilot IQ Database
-- This script sets up the database with required extensions and initial data

-- Enable required extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgvector";

-- Create initial admin account
INSERT INTO accounts (id, name, domain, is_active, settings, created_at, updated_at)
VALUES (
    uuid_generate_v4(),
    'FreightPilot Demo',
    'demo.freightpilot.com',
    true,
    '{"theme": "light", "notifications": true}',
    NOW(),
    NOW()
) ON CONFLICT DO NOTHING;

-- Create sample facilities
INSERT INTO facilities (id, name, address, latitude, longitude, facility_type, is_active, operating_hours, capacity, notes, created_at, updated_at)
VALUES 
(
    uuid_generate_v4(),
    'Los Angeles Distribution Center',
    '1234 Industrial Blvd, Los Angeles, CA 90021',
    34.0522,
    -118.2437,
    'distribution_center',
    true,
    '{"monday": "06:00-18:00", "tuesday": "06:00-18:00", "wednesday": "06:00-18:00", "thursday": "06:00-18:00", "friday": "06:00-18:00", "saturday": "08:00-16:00", "sunday": "closed"}',
    50000.0,
    'Main West Coast distribution hub',
    NOW(),
    NOW()
),
(
    uuid_generate_v4(),
    'Chicago Logistics Hub',
    '5678 Warehouse Way, Chicago, IL 60608',
    41.8781,
    -87.6298,
    'warehouse',
    true,
    '{"monday": "05:00-19:00", "tuesday": "05:00-19:00", "wednesday": "05:00-19:00", "thursday": "05:00-19:00", "friday": "05:00-19:00", "saturday": "07:00-15:00", "sunday": "closed"}',
    75000.0,
    'Central US logistics hub',
    NOW(),
    NOW()
),
(
    uuid_generate_v4(),
    'New York Fulfillment Center',
    '9012 Commerce St, Bronx, NY 10451',
    40.7128,
    -74.0060,
    'fulfillment_center',
    true,
    '{"monday": "06:00-18:00", "tuesday": "06:00-18:00", "wednesday": "06:00-18:00", "thursday": "06:00-18:00", "friday": "06:00-18:00", "saturday": "08:00-16:00", "sunday": "closed"}',
    40000.0,
    'East Coast fulfillment operations',
    NOW(),
    NOW()
) ON CONFLICT DO NOTHING;

-- Create sample vehicles
INSERT INTO vehicles (id, vehicle_number, vehicle_type, make, model, year, license_plate, capacity_kg, capacity_cbm, fuel_type, is_active, notes, created_at, updated_at)
VALUES
(
    uuid_generate_v4(),
    'TRUCK-001',
    'truck',
    'Freightliner',
    'Cascadia',
    2022,
    'CA-FP001',
    26000.0,
    76.0,
    'diesel',
    true,
    'Long-haul truck for cross-country routes',
    NOW(),
    NOW()
),
(
    uuid_generate_v4(),
    'TRUCK-002', 
    'truck',
    'Peterbilt',
    '579',
    2023,
    'IL-FP002',
    26000.0,
    76.0,
    'diesel',
    true,
    'Regional delivery truck',
    NOW(),
    NOW()
),
(
    uuid_generate_v4(),
    'VAN-001',
    'van',
    'Mercedes',
    'Sprinter',
    2023,
    'NY-FP003',
    3500.0,
    15.0,
    'diesel',
    true,
    'Last-mile delivery van',
    NOW(),
    NOW()
) ON CONFLICT DO NOTHING;

-- Create sample drivers
INSERT INTO drivers (id, driver_number, first_name, last_name, email, phone, license_number, license_expiry, is_active, notes, created_at, updated_at)
VALUES
(
    uuid_generate_v4(),
    'DRV-001',
    'John',
    'Smith',
    'john.smith@freightpilot.com',
    '+1-555-0101',
    'CDL123456789',
    '2026-12-31',
    true,
    'Experienced long-haul driver, 15+ years',
    NOW(),
    NOW()
),
(
    uuid_generate_v4(),
    'DRV-002',
    'Sarah',
    'Johnson',
    'sarah.johnson@freightpilot.com',
    '+1-555-0102',
    'CDL987654321',
    '2025-08-15',
    true,
    'Regional specialist, excellent safety record',
    NOW(),
    NOW()
),
(
    uuid_generate_v4(),
    'DRV-003',
    'Mike',
    'Davis',
    'mike.davis@freightpilot.com',
    '+1-555-0103',
    'CDL456789123',
    '2027-03-20',
    true,
    'Local delivery expert, customer service focused',
    NOW(),
    NOW()
) ON CONFLICT DO NOTHING;

-- Create indexes for better performance
CREATE INDEX IF NOT EXISTS idx_shipments_status ON shipments(status);
CREATE INDEX IF NOT EXISTS idx_shipments_tracking ON shipments(tracking_number);
CREATE INDEX IF NOT EXISTS idx_shipments_account ON shipments(account_id);
CREATE INDEX IF NOT EXISTS idx_shipments_created_at ON shipments(created_at);
CREATE INDEX IF NOT EXISTS idx_routes_status ON routes(status);
CREATE INDEX IF NOT EXISTS idx_events_entity ON events(entity_type, entity_id);
CREATE INDEX IF NOT EXISTS idx_events_created_at ON events(created_at);

-- Create vector index for embeddings (if using pgvector)
CREATE INDEX IF NOT EXISTS idx_embeddings_vector ON embeddings USING ivfflat (vector vector_cosine_ops);

COMMIT;
