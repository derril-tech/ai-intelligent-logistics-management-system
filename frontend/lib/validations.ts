import * as z from "zod"

// User validation schemas
export const loginSchema = z.object({
  email: z.string().email("Invalid email address"),
  password: z.string().min(1, "Password is required"),
})

export const registerSchema = z.object({
  name: z.string().min(2, "Name must be at least 2 characters"),
  email: z.string().email("Invalid email address"),
  password: z.string().min(8, "Password must be at least 8 characters"),
  confirmPassword: z.string(),
}).refine((data) => data.password === data.confirmPassword, {
  message: "Passwords don't match",
  path: ["confirmPassword"],
})

export const forgotPasswordSchema = z.object({
  email: z.string().email("Invalid email address"),
})

export const resetPasswordSchema = z.object({
  token: z.string(),
  password: z.string().min(8, "Password must be at least 8 characters"),
  confirmPassword: z.string(),
}).refine((data) => data.password === data.confirmPassword, {
  message: "Passwords don't match",
  path: ["confirmPassword"],
})

// Shipment validation schemas
export const shipmentCreateSchema = z.object({
  origin_id: z.string().uuid("Invalid origin facility"),
  destination_id: z.string().uuid("Invalid destination facility"),
  service_level: z.enum(["standard", "express", "premium"]),
  weight_kg: z.number().positive("Weight must be positive"),
  volume_cbm: z.number().positive("Volume must be positive").optional(),
  hazmat_flag: z.boolean().default(false),
  temperature_controlled: z.boolean().default(false),
  fragile: z.boolean().default(false),
  promised_at: z.string().datetime("Invalid delivery date"),
  notes: z.string().optional(),
})

export const shipmentUpdateSchema = shipmentCreateSchema.partial()

// Route validation schemas
export const routeOptimizationSchema = z.object({
  shipments: z.array(z.string().uuid("Invalid shipment ID")),
  vehicle_id: z.string().uuid("Invalid vehicle ID").optional(),
  driver_id: z.string().uuid("Invalid driver ID").optional(),
  constraints: z.object({
    max_distance_km: z.number().positive().optional(),
    max_duration_hours: z.number().positive().optional(),
    avoid_tolls: z.boolean().default(false),
    avoid_highways: z.boolean().default(false),
  }).optional(),
})

// Tender validation schemas
export const tenderCreateSchema = z.object({
  title: z.string().min(5, "Title must be at least 5 characters"),
  description: z.string().optional(),
  origin_location: z.string().min(1, "Origin location is required"),
  destination_location: z.string().min(1, "Destination location is required"),
  weight_kg: z.number().positive("Weight must be positive").optional(),
  volume_cbm: z.number().positive("Volume must be positive").optional(),
  service_level: z.enum(["standard", "express", "premium"]),
  budget_range_min: z.number().positive("Minimum budget must be positive").optional(),
  budget_range_max: z.number().positive("Maximum budget must be positive").optional(),
  pickup_date: z.string().datetime("Invalid pickup date"),
  delivery_date: z.string().datetime("Invalid delivery date"),
})

export const tenderResponseSchema = z.object({
  tender_id: z.string().uuid("Invalid tender ID"),
  bid_amount: z.number().positive("Bid amount must be positive"),
  proposed_pickup_date: z.string().datetime("Invalid pickup date").optional(),
  proposed_delivery_date: z.string().datetime("Invalid delivery date").optional(),
  notes: z.string().optional(),
})

// Analytics validation schemas
export const analyticsDateRangeSchema = z.object({
  start_date: z.string().datetime("Invalid start date"),
  end_date: z.string().datetime("Invalid end date"),
  granularity: z.enum(["hour", "day", "week", "month"]).default("day"),
})

export const facilityDwellTimeSchema = z.object({
  facility_id: z.string().uuid("Invalid facility ID"),
  start_date: z.string().datetime("Invalid start date"),
  end_date: z.string().datetime("Invalid end date"),
})

// Common validation schemas
export const paginationSchema = z.object({
  page: z.number().int().positive().default(1),
  size: z.number().int().positive().max(100).default(20),
})

export const searchSchema = z.object({
  query: z.string().min(1, "Search query is required"),
  filters: z.record(z.any()).optional(),
  sort_by: z.string().optional(),
  sort_order: z.enum(["asc", "desc"]).default("asc"),
})

// Type exports
export type LoginFormData = z.infer<typeof loginSchema>
export type RegisterFormData = z.infer<typeof registerSchema>
export type ForgotPasswordFormData = z.infer<typeof forgotPasswordSchema>
export type ResetPasswordFormData = z.infer<typeof resetPasswordSchema>
export type ShipmentCreateData = z.infer<typeof shipmentCreateSchema>
export type ShipmentUpdateData = z.infer<typeof shipmentUpdateSchema>
export type RouteOptimizationData = z.infer<typeof routeOptimizationSchema>
export type TenderCreateData = z.infer<typeof tenderCreateSchema>
export type TenderResponseData = z.infer<typeof tenderResponseSchema>
export type AnalyticsDateRangeData = z.infer<typeof analyticsDateRangeSchema>
export type FacilityDwellTimeData = z.infer<typeof facilityDwellTimeSchema>
export type PaginationData = z.infer<typeof paginationSchema>
export type SearchData = z.infer<typeof searchSchema>
