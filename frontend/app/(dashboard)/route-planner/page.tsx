import { Metadata } from "next"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"
import { 
  Route,
  MapPin,
  Clock,
  Truck,
  Zap,
  Settings,
  Play,
  Pause,
  RotateCcw
} from "lucide-react"

export const metadata: Metadata = {
  title: "Route Planner | FreightPilot IQ",
  description: "AI-powered route optimization and planning",
}

// Mock data for demonstration
const mockRoutes = [
  {
    id: "1",
    name: "Route LA-Vegas-Phoenix",
    status: "planned",
    shipmentCount: 8,
    totalDistance: 745.2,
    estimatedDuration: 12.5,
    optimizationScore: 94.8,
    vehicle: "Truck-001",
    driver: "John Smith",
    createdAt: "2024-12-01T09:00:00Z"
  },
  {
    id: "2", 
    name: "Route Chicago-Detroit-Milwaukee",
    status: "in_progress",
    shipmentCount: 6,
    totalDistance: 523.1,
    estimatedDuration: 8.2,
    optimizationScore: 91.3,
    vehicle: "Truck-002",
    driver: "Sarah Johnson",
    createdAt: "2024-12-01T07:30:00Z"
  },
  {
    id: "3",
    name: "Route Miami-Tampa-Jacksonville",
    status: "completed",
    shipmentCount: 5,
    totalDistance: 387.9,
    estimatedDuration: 6.8,
    optimizationScore: 88.7,
    vehicle: "Truck-003",
    driver: "Mike Davis",
    createdAt: "2024-11-30T14:15:00Z"
  }
]

const mockUnassignedShipments = [
  {
    id: "1",
    trackingNumber: "FP20241201XYZ789",
    origin: "San Francisco, CA",
    destination: "Sacramento, CA",
    weight: 125.3,
    serviceLevel: "express"
  },
  {
    id: "2",
    trackingNumber: "FP20241201ABC456",
    origin: "Portland, OR",
    destination: "Eugene, OR", 
    weight: 89.7,
    serviceLevel: "standard"
  },
  {
    id: "3",
    trackingNumber: "FP20241201DEF123",
    origin: "Spokane, WA",
    destination: "Yakima, WA",
    weight: 156.8,
    serviceLevel: "premium"
  }
]

const getStatusBadge = (status: string) => {
  const statusConfig = {
    planned: { label: "Planned", variant: "secondary" as const, icon: Settings },
    in_progress: { label: "In Progress", variant: "default" as const, icon: Play },
    completed: { label: "Completed", variant: "default" as const, icon: Badge },
    cancelled: { label: "Cancelled", variant: "destructive" as const, icon: Pause }
  }
  
  const config = statusConfig[status as keyof typeof statusConfig] || statusConfig.planned
  const IconComponent = config.icon
  
  return (
    <Badge variant={config.variant} className="flex items-center gap-1">
      <IconComponent className="h-3 w-3" />
      {config.label}
    </Badge>
  )
}

const getOptimizationScoreColor = (score: number) => {
  if (score >= 90) return "text-green-600"
  if (score >= 80) return "text-yellow-600"
  return "text-red-600"
}

export default function RoutePlannerPage() {
  return (
    <div className="container mx-auto py-6 space-y-6">
      {/* Header */}
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold">Route Planner</h1>
          <p className="text-muted-foreground">
            AI-powered route optimization and planning
          </p>
        </div>
        <div className="flex gap-2">
          <Button variant="outline">
            <RotateCcw className="h-4 w-4 mr-2" />
            Auto-Optimize
          </Button>
          <Button>
            <Zap className="h-4 w-4 mr-2" />
            Create Route
          </Button>
        </div>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Active Routes</CardTitle>
            <Route className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">12</div>
            <p className="text-xs text-muted-foreground">
              +2 from yesterday
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Total Distance</CardTitle>
            <MapPin className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">2,847 km</div>
            <p className="text-xs text-muted-foreground">
              Across all active routes
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Avg Optimization</CardTitle>
            <Zap className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">91.6%</div>
            <p className="text-xs text-muted-foreground">
              AI optimization score
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Time Saved</CardTitle>
            <Clock className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">47.2h</div>
            <p className="text-xs text-muted-foreground">
              This month
            </p>
          </CardContent>
        </Card>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Active Routes */}
        <div className="lg:col-span-2">
          <Card>
            <CardHeader>
              <CardTitle>Active Routes</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-4">
                {mockRoutes.map((route) => (
                  <div
                    key={route.id}
                    className="flex items-center justify-between p-4 border rounded-lg hover:bg-muted/50 transition-colors"
                  >
                    <div className="flex items-center space-x-4">
                      <div className="flex flex-col">
                        <div className="font-medium">{route.name}</div>
                        <div className="text-sm text-muted-foreground flex items-center gap-4">
                          <span className="flex items-center">
                            <Truck className="h-3 w-3 mr-1" />
                            {route.vehicle}
                          </span>
                          <span>{route.driver}</span>
                        </div>
                      </div>
                    </div>

                    <div className="flex items-center space-x-4">
                      <div className="text-right">
                        <div className="text-sm font-medium">{route.shipmentCount} shipments</div>
                        <div className="text-xs text-muted-foreground">
                          {route.totalDistance} km • {route.estimatedDuration}h
                        </div>
                      </div>

                      <div className="text-right">
                        <div className={`text-sm font-medium ${getOptimizationScoreColor(route.optimizationScore)}`}>
                          {route.optimizationScore}% optimal
                        </div>
                        <div className="text-xs">
                          {getStatusBadge(route.status)}
                        </div>
                      </div>

                      <div className="flex gap-2">
                        {route.status === "planned" && (
                          <Button size="sm">
                            <Play className="h-3 w-3 mr-1" />
                            Start
                          </Button>
                        )}
                        {route.status === "in_progress" && (
                          <Button size="sm" variant="outline">
                            <Pause className="h-3 w-3 mr-1" />
                            Pause
                          </Button>
                        )}
                        <Button size="sm" variant="outline">
                          View
                        </Button>
                      </div>
                    </div>
                  </div>
                ))}
              </div>

              {mockRoutes.length === 0 && (
                <div className="text-center py-12">
                  <Route className="mx-auto h-12 w-12 text-muted-foreground" />
                  <h3 className="mt-4 text-lg font-medium">No active routes</h3>
                  <p className="mt-2 text-muted-foreground">
                    Create your first optimized route to get started.
                  </p>
                  <Button className="mt-4">
                    <Zap className="h-4 w-4 mr-2" />
                    Create Route
                  </Button>
                </div>
              )}
            </CardContent>
          </Card>
        </div>

        {/* Unassigned Shipments */}
        <div>
          <Card>
            <CardHeader>
              <CardTitle>Unassigned Shipments</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-3">
                {mockUnassignedShipments.map((shipment) => (
                  <div
                    key={shipment.id}
                    className="p-3 border rounded-lg hover:bg-muted/50 transition-colors cursor-pointer"
                  >
                    <div className="flex justify-between items-start mb-2">
                      <div className="text-sm font-medium">
                        {shipment.trackingNumber}
                      </div>
                      <Badge variant="outline" className="text-xs">
                        {shipment.serviceLevel}
                      </Badge>
                    </div>
                    <div className="text-xs text-muted-foreground mb-2">
                      <div className="flex items-center">
                        <MapPin className="h-3 w-3 mr-1" />
                        {shipment.origin}
                      </div>
                      <div className="flex items-center mt-1">
                        <MapPin className="h-3 w-3 mr-1" />
                        {shipment.destination}
                      </div>
                    </div>
                    <div className="flex justify-between items-center">
                      <span className="text-xs text-muted-foreground">
                        {shipment.weight} kg
                      </span>
                      <Button size="sm" variant="outline" className="h-6 text-xs">
                        Add to Route
                      </Button>
                    </div>
                  </div>
                ))}
              </div>

              {mockUnassignedShipments.length === 0 && (
                <div className="text-center py-8">
                  <div className="text-sm text-muted-foreground">
                    All shipments are assigned to routes
                  </div>
                </div>
              )}
            </CardContent>
          </Card>

          {/* Quick Actions */}
          <Card className="mt-6">
            <CardHeader>
              <CardTitle>Quick Actions</CardTitle>
            </CardHeader>
            <CardContent className="space-y-2">
              <Button variant="outline" className="w-full justify-start">
                <Zap className="h-4 w-4 mr-2" />
                Auto-Optimize All Routes
              </Button>
              <Button variant="outline" className="w-full justify-start">
                <RotateCcw className="h-4 w-4 mr-2" />
                Re-optimize Selected
              </Button>
              <Button variant="outline" className="w-full justify-start">
                <Settings className="h-4 w-4 mr-2" />
                Optimization Settings
              </Button>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  )
}
