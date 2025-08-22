import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { 
  Truck, 
  Route, 
  Clock, 
  AlertTriangle,
  TrendingUp,
  MapPin,
  Package
} from 'lucide-react'

export default function ControlTowerPage() {
  return (
    <div className="container mx-auto p-6 space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold">Control Tower</h1>
          <p className="text-muted-foreground">
            Real-time logistics operations overview
          </p>
        </div>
        <Badge variant="secondary" className="text-sm">
          <Clock className="w-3 h-3 mr-1" />
          Live Updates
        </Badge>
      </div>

      {/* KPI Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <Card className="logistics-card">
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Active Shipments</CardTitle>
            <Package className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">1,247</div>
            <p className="text-xs text-muted-foreground">
              +12% from last hour
            </p>
          </CardContent>
        </Card>

        <Card className="logistics-card">
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">On-Time Performance</CardTitle>
            <TrendingUp className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">94.2%</div>
            <p className="text-xs text-muted-foreground">
              +2.1% from yesterday
            </p>
          </CardContent>
        </Card>

        <Card className="logistics-card">
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Active Routes</CardTitle>
            <Route className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">89</div>
            <p className="text-xs text-muted-foreground">
              12 being optimized
            </p>
          </CardContent>
        </Card>

        <Card className="logistics-card">
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Exceptions</CardTitle>
            <AlertTriangle className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">7</div>
            <p className="text-xs text-muted-foreground">
              3 require attention
            </p>
          </CardContent>
        </Card>
      </div>

      {/* Main Content Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Shipment List */}
        <div className="lg:col-span-2">
          <Card className="logistics-card">
            <CardHeader>
              <CardTitle>Recent Shipments</CardTitle>
              <CardDescription>
                Latest shipment updates and status changes
              </CardDescription>
            </CardHeader>
            <CardContent>
              <div className="space-y-4">
                {[
                  {
                    id: 'SH-001',
                    origin: 'New York, NY',
                    destination: 'Los Angeles, CA',
                    status: 'active',
                    eta: '2024-01-15T14:00:00Z',
                    driver: 'John Smith'
                  },
                  {
                    id: 'SH-002',
                    origin: 'Chicago, IL',
                    destination: 'Miami, FL',
                    status: 'delayed',
                    eta: '2024-01-15T16:30:00Z',
                    driver: 'Sarah Johnson'
                  },
                  {
                    id: 'SH-003',
                    origin: 'Seattle, WA',
                    destination: 'Denver, CO',
                    status: 'completed',
                    eta: '2024-01-15T12:00:00Z',
                    driver: 'Mike Wilson'
                  }
                ].map((shipment) => (
                  <div key={shipment.id} className="flex items-center justify-between p-4 border rounded-lg">
                    <div className="flex items-center space-x-4">
                      <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-primary/10">
                        <Truck className="h-5 w-5 text-primary" />
                      </div>
                      <div>
                        <p className="font-medium">{shipment.id}</p>
                        <p className="text-sm text-muted-foreground">
                          {shipment.origin} → {shipment.destination}
                        </p>
                        <p className="text-xs text-muted-foreground">
                          Driver: {shipment.driver}
                        </p>
                      </div>
                    </div>
                    <div className="text-right">
                      <Badge 
                        variant={
                          shipment.status === 'active' ? 'default' :
                          shipment.status === 'delayed' ? 'destructive' :
                          'secondary'
                        }
                      >
                        {shipment.status}
                      </Badge>
                      <p className="text-xs text-muted-foreground mt-1">
                        ETA: {new Date(shipment.eta).toLocaleTimeString()}
                      </p>
                    </div>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Alerts and Notifications */}
        <div>
          <Card className="logistics-card">
            <CardHeader>
              <CardTitle>Alerts & Notifications</CardTitle>
              <CardDescription>
                Real-time alerts and system notifications
              </CardDescription>
            </CardHeader>
            <CardContent>
              <div className="space-y-4">
                {[
                  {
                    type: 'warning',
                    title: 'Weather Alert',
                    message: 'Heavy rain expected in Chicago area',
                    time: '2 min ago'
                  },
                  {
                    type: 'error',
                    title: 'Route Deviation',
                    message: 'Vehicle SH-002 off route by 5 miles',
                    time: '5 min ago'
                  },
                  {
                    type: 'info',
                    title: 'ETA Update',
                    message: 'Shipment SH-001 ETA updated to 14:30',
                    time: '8 min ago'
                  }
                ].map((alert, index) => (
                  <div key={index} className="flex items-start space-x-3 p-3 border rounded-lg">
                    <div className={`flex h-8 w-8 items-center justify-center rounded-full ${
                      alert.type === 'warning' ? 'bg-warning/10' :
                      alert.type === 'error' ? 'bg-error/10' :
                      'bg-info/10'
                    }`}>
                      <AlertTriangle className={`h-4 w-4 ${
                        alert.type === 'warning' ? 'text-warning' :
                        alert.type === 'error' ? 'text-error' :
                        'text-info'
                      }`} />
                    </div>
                    <div className="flex-1">
                      <p className="font-medium text-sm">{alert.title}</p>
                      <p className="text-xs text-muted-foreground">{alert.message}</p>
                      <p className="text-xs text-muted-foreground mt-1">{alert.time}</p>
                    </div>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        </div>
      </div>

      {/* Map Placeholder */}
      <Card className="logistics-card">
        <CardHeader>
          <CardTitle>Live Operations Map</CardTitle>
          <CardDescription>
            Real-time vehicle tracking and route visualization
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="h-96 bg-muted rounded-lg flex items-center justify-center">
            <div className="text-center">
              <MapPin className="h-12 w-12 text-muted-foreground mx-auto mb-4" />
              <p className="text-muted-foreground">Map component will be implemented here</p>
              <p className="text-sm text-muted-foreground">
                Real-time vehicle positions and route overlays
              </p>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
