export interface Shipment {
  id: string
  account_id: string
  origin_id: string
  destination_id: string
  created_by: string
  service_level: ServiceLevel
  weight_kg: number
  volume_cbm?: number
  hazmat_flag: boolean
  temperature_controlled: boolean
  fragile: boolean
  promised_at: string
  actual_delivery_at?: string
  status: ShipmentStatus
  current_location_lat?: number
  current_location_lon?: number
  current_location_updated_at?: string
  route_id?: string
  vehicle_id?: string
  driver_id?: string
  tracking_number: string
  reference_number?: string
  notes?: string
  created_at: string
  updated_at: string
  
  // Related data
  origin?: Facility
  destination?: Facility
  route?: Route
  vehicle?: Vehicle
  driver?: Driver
  events?: Event[]
}

export interface ShipmentCreate {
  origin_id: string
  destination_id: string
  service_level: ServiceLevel
  weight_kg: number
  volume_cbm?: number
  hazmat_flag?: boolean
  temperature_controlled?: boolean
  fragile?: boolean
  promised_at: string
  notes?: string
}

export interface ShipmentUpdate {
  origin_id?: string
  destination_id?: string
  service_level?: ServiceLevel
  weight_kg?: number
  volume_cbm?: number
  hazmat_flag?: boolean
  temperature_controlled?: boolean
  fragile?: boolean
  promised_at?: string
  notes?: string
}

export interface ShipmentStatusUpdate {
  status: ShipmentStatus
  location_lat?: number
  location_lon?: number
  notes?: string
}

export interface ShipmentLocationUpdate {
  latitude: number
  longitude: number
  timestamp: string
  notes?: string
}

export interface ShipmentListResponse {
  shipments: Shipment[]
  total: number
  page: number
  size: number
  pages: number
}

export interface ShipmentFilters {
  status?: ShipmentStatus[]
  service_level?: ServiceLevel[]
  origin_id?: string[]
  destination_id?: string[]
  created_by?: string[]
  vehicle_id?: string[]
  driver_id?: string[]
  date_from?: string
  date_to?: string
  weight_min?: number
  weight_max?: number
  hazmat_flag?: boolean
  temperature_controlled?: boolean
  fragile?: boolean
}

export interface ShipmentSearch {
  query: string
  filters?: ShipmentFilters
  sort_by?: string
  sort_order?: "asc" | "desc"
  page?: number
  size?: number
}

export enum ShipmentStatus {
  PENDING = "pending",
  CONFIRMED = "confirmed",
  PICKED_UP = "picked_up",
  IN_TRANSIT = "in_transit",
  OUT_FOR_DELIVERY = "out_for_delivery",
  DELIVERED = "delivered",
  CANCELLED = "cancelled",
  EXCEPTION = "exception",
}

export enum ServiceLevel {
  STANDARD = "standard",
  EXPRESS = "express",
  PREMIUM = "premium",
}

export interface Facility {
  id: string
  name: string
  address: string
  latitude: number
  longitude: number
  facility_type: string
  is_active: boolean
  operating_hours?: string
  capacity?: number
  notes?: string
  created_at: string
  updated_at: string
}

export interface Route {
  id: string
  vehicle_id?: string
  driver_id?: string
  assigned_user?: string
  status: RouteStatus
  total_distance_km: number
  total_cost: number
  estimated_duration_hours: number
  optimization_score: number
  notes?: string
  created_at: string
  updated_at: string
  
  // Related data
  vehicle?: Vehicle
  driver?: Driver
  shipments?: Shipment[]
}

export enum RouteStatus {
  PLANNED = "planned",
  IN_PROGRESS = "in_progress",
  COMPLETED = "completed",
  CANCELLED = "cancelled",
}

export interface Vehicle {
  id: string
  vehicle_number: string
  vehicle_type: string
  make?: string
  model?: string
  year?: number
  license_plate?: string
  capacity_kg?: number
  capacity_cbm?: number
  fuel_type?: string
  is_active: boolean
  current_location_lat?: number
  current_location_lon?: number
  last_location_update?: string
  notes?: string
  created_at: string
  updated_at: string
}

export interface Driver {
  id: string
  driver_number: string
  first_name: string
  last_name: string
  email?: string
  phone?: string
  license_number?: string
  license_expiry?: string
  is_active: boolean
  current_location_lat?: number
  current_location_lon?: number
  last_location_update?: string
  notes?: string
  created_at: string
  updated_at: string
}

export interface Event {
  id: string
  event_type: EventType
  entity_type: string
  entity_id: string
  user_id?: string
  title: string
  description?: string
  metadata?: Record<string, any>
  severity: string
  is_resolved: boolean
  resolved_at?: string
  resolved_by?: string
  created_at: string
  updated_at: string
}

export enum EventType {
  SHIPMENT_CREATED = "shipment_created",
  SHIPMENT_PICKED_UP = "shipment_picked_up",
  SHIPMENT_IN_TRANSIT = "shipment_in_transit",
  SHIPMENT_DELIVERED = "shipment_delivered",
  SHIPMENT_DELAYED = "shipment_delayed",
  ROUTE_OPTIMIZED = "route_optimized",
  TENDER_PUBLISHED = "tender_published",
  TENDER_AWARDED = "tender_awarded",
  EXCEPTION_RAISED = "exception_raised",
  EXCEPTION_RESOLVED = "exception_resolved",
}
