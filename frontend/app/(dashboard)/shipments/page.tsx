import { Metadata } from "next"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"
import { Input } from "@/components/ui/input"
import { 
  Package, 
  Search, 
  Filter, 
  Plus,
  Truck,
  MapPin,
  Clock,
  AlertCircle
} from "lucide-react"

export const metadata: Metadata = {
  title: "Shipments | FreightPilot IQ",
  description: "Manage and track your shipments",
}

// Mock data for demonstration
const mockShipments = [
  {
    id: "1",
    trackingNumber: "FP20241201ABC123",
    origin: "Los Angeles, CA",
    destination: "New York, NY",
    status: "in_transit",
    serviceLevel: "express",
    weight: 150.5,
    promisedAt: "2024-12-05T10:00:00Z",
    createdAt: "2024-12-01T08:30:00Z"
  },
  {
    id: "2",
    trackingNumber: "FP20241201DEF456",
    origin: "Chicago, IL",
    destination: "Miami, FL",
    status: "delivered",
    serviceLevel: "standard",
    weight: 89.2,
    promisedAt: "2024-12-03T14:00:00Z",
    createdAt: "2024-11-30T15:45:00Z"
  },
  {
    id: "3",
    trackingNumber: "FP20241201GHI789",
    origin: "Seattle, WA",
    destination: "Dallas, TX",
    status: "exception",
    serviceLevel: "premium",
    weight: 203.8,
    promisedAt: "2024-12-04T09:00:00Z",
    createdAt: "2024-12-01T12:15:00Z"
  },
  {
    id: "4",
    trackingNumber: "FP20241201JKL012",
    origin: "Phoenix, AZ",
    destination: "Denver, CO",
    status: "pending",
    serviceLevel: "standard",
    weight: 67.3,
    promisedAt: "2024-12-06T16:00:00Z",
    createdAt: "2024-12-01T14:20:00Z"
  }
]

const getStatusBadge = (status: string) => {
  const statusConfig = {
    pending: { label: "Pending", variant: "secondary" as const },
    confirmed: { label: "Confirmed", variant: "default" as const },
    picked_up: { label: "Picked Up", variant: "default" as const },
    in_transit: { label: "In Transit", variant: "default" as const },
    out_for_delivery: { label: "Out for Delivery", variant: "default" as const },
    delivered: { label: "Delivered", variant: "default" as const },
    cancelled: { label: "Cancelled", variant: "destructive" as const },
    exception: { label: "Exception", variant: "destructive" as const }
  }
  
  const config = statusConfig[status as keyof typeof statusConfig] || statusConfig.pending
  return <Badge variant={config.variant}>{config.label}</Badge>
}

const getServiceLevelBadge = (level: string) => {
  const levelConfig = {
    standard: { label: "Standard", variant: "outline" as const },
    express: { label: "Express", variant: "default" as const },
    premium: { label: "Premium", variant: "secondary" as const }
  }
  
  const config = levelConfig[level as keyof typeof levelConfig] || levelConfig.standard
  return <Badge variant={config.variant}>{config.label}</Badge>
}

const formatDate = (dateString: string) => {
  return new Date(dateString).toLocaleDateString("en-US", {
    month: "short",
    day: "numeric",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit"
  })
}

export default function ShipmentsPage() {
  return (
    <div className="container mx-auto py-6 space-y-6">
      {/* Header */}
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold">Shipments</h1>
          <p className="text-muted-foreground">
            Manage and track your shipments
          </p>
        </div>
        <Button>
          <Plus className="h-4 w-4 mr-2" />
          Create Shipment
        </Button>
      </div>

      {/* Filters and Search */}
      <Card>
        <CardContent className="pt-6">
          <div className="flex flex-col sm:flex-row gap-4">
            <div className="flex-1">
              <div className="relative">
                <Search className="absolute left-2 top-2.5 h-4 w-4 text-muted-foreground" />
                <Input
                  placeholder="Search by tracking number, origin, destination..."
                  className="pl-8"
                />
              </div>
            </div>
            <Button variant="outline">
              <Filter className="h-4 w-4 mr-2" />
              Filters
            </Button>
          </div>
        </CardContent>
      </Card>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Total Shipments</CardTitle>
            <Package className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">1,234</div>
            <p className="text-xs text-muted-foreground">
              +12% from last month
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">In Transit</CardTitle>
            <Truck className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">89</div>
            <p className="text-xs text-muted-foreground">
              Active shipments
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">On-Time Rate</CardTitle>
            <Clock className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">94.2%</div>
            <p className="text-xs text-muted-foreground">
              Last 30 days
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Exceptions</CardTitle>
            <AlertCircle className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">7</div>
            <p className="text-xs text-muted-foreground">
              Require attention
            </p>
          </CardContent>
        </Card>
      </div>

      {/* Shipments List */}
      <Card>
        <CardHeader>
          <CardTitle>Recent Shipments</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {mockShipments.map((shipment) => (
              <div
                key={shipment.id}
                className="flex items-center justify-between p-4 border rounded-lg hover:bg-muted/50 transition-colors cursor-pointer"
              >
                <div className="flex items-center space-x-4">
                  <div className="flex flex-col">
                    <div className="font-medium">{shipment.trackingNumber}</div>
                    <div className="text-sm text-muted-foreground flex items-center">
                      <MapPin className="h-3 w-3 mr-1" />
                      {shipment.origin} → {shipment.destination}
                    </div>
                  </div>
                </div>

                <div className="flex items-center space-x-4">
                  <div className="text-right">
                    <div className="text-sm font-medium">{shipment.weight} kg</div>
                    <div className="text-xs text-muted-foreground">
                      {getServiceLevelBadge(shipment.serviceLevel)}
                    </div>
                  </div>

                  <div className="text-right">
                    <div className="text-sm">
                      {getStatusBadge(shipment.status)}
                    </div>
                    <div className="text-xs text-muted-foreground">
                      Due: {formatDate(shipment.promisedAt)}
                    </div>
                  </div>

                  <Button variant="outline" size="sm">
                    View Details
                  </Button>
                </div>
              </div>
            ))}
          </div>

          {mockShipments.length === 0 && (
            <div className="text-center py-12">
              <Package className="mx-auto h-12 w-12 text-muted-foreground" />
              <h3 className="mt-4 text-lg font-medium">No shipments found</h3>
              <p className="mt-2 text-muted-foreground">
                Create your first shipment to get started.
              </p>
              <Button className="mt-4">
                <Plus className="h-4 w-4 mr-2" />
                Create Shipment
              </Button>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  )
}
