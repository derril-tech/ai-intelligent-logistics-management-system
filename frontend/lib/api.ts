import { toast } from "@/hooks/use-toast"

// API base configuration
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000"

// Request timeout
const REQUEST_TIMEOUT = 30000 // 30 seconds

// Default headers
const getDefaultHeaders = (): HeadersInit => ({
  "Content-Type": "application/json",
  "Accept": "application/json",
})

// Get auth token from localStorage
const getAuthToken = (): string | null => {
  if (typeof window === "undefined") return null
  return localStorage.getItem("access_token")
}

// Add auth header if token exists
const getAuthHeaders = (): HeadersInit => {
  const token = getAuthToken()
  const headers = getDefaultHeaders()
  
  if (token) {
    headers.Authorization = `Bearer ${token}`
  }
  
  return headers
}

// Generic API request function
async function apiRequest<T>(
  endpoint: string,
  options: RequestInit = {}
): Promise<T> {
  const url = `${API_BASE_URL}${endpoint}`
  const headers = getAuthHeaders()
  
  const config: RequestInit = {
    headers,
    ...options,
  }

  // Add timeout
  const controller = new AbortController()
  const timeoutId = setTimeout(() => controller.abort(), REQUEST_TIMEOUT)
  config.signal = controller.signal

  try {
    const response = await fetch(url, config)
    clearTimeout(timeoutId)

    // Handle different response types
    const contentType = response.headers.get("content-type")
    let data: any

    if (contentType?.includes("application/json")) {
      data = await response.json()
    } else {
      data = await response.text()
    }

    // Handle HTTP errors
    if (!response.ok) {
      // Handle 401 Unauthorized
      if (response.status === 401) {
        // Clear invalid token
        localStorage.removeItem("access_token")
        localStorage.removeItem("refresh_token")
        
        // Redirect to login
        if (typeof window !== "undefined") {
          window.location.href = "/login"
        }
        
        throw new Error("Authentication required")
      }

      // Handle other errors
      const errorMessage = data?.message || data?.detail || `HTTP ${response.status}`
      throw new Error(errorMessage)
    }

    return data
  } catch (error) {
    clearTimeout(timeoutId)
    
    if (error instanceof Error) {
      if (error.name === "AbortError") {
        throw new Error("Request timeout")
      }
      throw error
    }
    
    throw new Error("An unexpected error occurred")
  }
}

// API methods
export const api = {
  // GET request
  get: <T>(endpoint: string, params?: Record<string, any>): Promise<T> => {
    const url = new URL(`${API_BASE_URL}${endpoint}`)
    if (params) {
      Object.entries(params).forEach(([key, value]) => {
        if (value !== undefined && value !== null) {
          url.searchParams.append(key, String(value))
        }
      })
    }
    
    return apiRequest<T>(url.pathname + url.search)
  },

  // POST request
  post: <T>(endpoint: string, data?: any): Promise<T> => {
    return apiRequest<T>(endpoint, {
      method: "POST",
      body: data ? JSON.stringify(data) : undefined,
    })
  },

  // PUT request
  put: <T>(endpoint: string, data?: any): Promise<T> => {
    return apiRequest<T>(endpoint, {
      method: "PUT",
      body: data ? JSON.stringify(data) : undefined,
    })
  },

  // PATCH request
  patch: <T>(endpoint: string, data?: any): Promise<T> => {
    return apiRequest<T>(endpoint, {
      method: "PATCH",
      body: data ? JSON.stringify(data) : undefined,
    })
  },

  // DELETE request
  delete: <T>(endpoint: string): Promise<T> => {
    return apiRequest<T>(endpoint, {
      method: "DELETE",
    })
  },

  // File upload
  upload: <T>(endpoint: string, file: File, onProgress?: (progress: number) => void): Promise<T> => {
    return new Promise((resolve, reject) => {
      const xhr = new XMLHttpRequest()
      const formData = new FormData()
      formData.append("file", file)

      // Add auth header
      const token = getAuthToken()
      if (token) {
        xhr.setRequestHeader("Authorization", `Bearer ${token}`)
      }

      // Progress tracking
      if (onProgress) {
        xhr.upload.addEventListener("progress", (event) => {
          if (event.lengthComputable) {
            const progress = (event.loaded / event.total) * 100
            onProgress(progress)
          }
        })
      }

      xhr.addEventListener("load", () => {
        if (xhr.status >= 200 && xhr.status < 300) {
          try {
            const data = JSON.parse(xhr.responseText)
            resolve(data)
          } catch {
            resolve(xhr.responseText as T)
          }
        } else {
          reject(new Error(`Upload failed: ${xhr.status}`))
        }
      })

      xhr.addEventListener("error", () => {
        reject(new Error("Upload failed"))
      })

      xhr.open("POST", `${API_BASE_URL}${endpoint}`)
      xhr.send(formData)
    })
  },
}

// API endpoints
export const endpoints = {
  // Authentication
  auth: {
    login: "/api/v1/auth/login",
    refresh: "/api/v1/auth/refresh",
    logout: "/api/v1/auth/logout",
    me: "/api/v1/auth/me",
    passwordReset: "/api/v1/auth/password/reset",
    passwordResetConfirm: "/api/v1/auth/password/reset/confirm",
  },

  // Shipments
  shipments: {
    list: "/api/v1/shipments",
    create: "/api/v1/shipments",
    detail: (id: string) => `/api/v1/shipments/${id}`,
    update: (id: string) => `/api/v1/shipments/${id}`,
    delete: (id: string) => `/api/v1/shipments/${id}`,
    status: (id: string) => `/api/v1/shipments/${id}/status`,
    location: (id: string) => `/api/v1/shipments/${id}/location`,
  },

  // Routes
  routes: {
    optimize: "/api/v1/routes/optimize",
    detail: (id: string) => `/api/v1/routes/${id}`,
    reoptimize: (id: string) => `/api/v1/routes/${id}/reoptimize`,
  },

  // Tenders
  tenders: {
    create: "/api/v1/tenders/create",
    detail: (id: string) => `/api/v1/tenders/${id}`,
    respond: (id: string) => `/api/v1/tenders/${id}/respond`,
  },

  // Analytics
  analytics: {
    kpis: "/api/v1/analytics/kpis",
    trends: "/api/v1/analytics/trends",
    facilityDwellTime: (id: string) => `/api/v1/analytics/facilities/${id}/dwell-profile`,
  },

  // WebSocket
  websocket: "/api/v1/websocket",
}

// Error handling utility
export const handleApiError = (error: Error, showToast: boolean = true) => {
  console.error("API Error:", error)
  
  if (showToast) {
    toast({
      title: "Error",
      description: error.message,
      variant: "destructive",
    })
  }
  
  return error
}

// Success handling utility
export const handleApiSuccess = (message: string, showToast: boolean = true) => {
  if (showToast) {
    toast({
      title: "Success",
      description: message,
    })
  }
}
