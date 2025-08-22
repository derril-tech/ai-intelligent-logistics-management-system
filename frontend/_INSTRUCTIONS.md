# Frontend Development Instructions - FreightPilot IQ

## 🎯 Overview
This directory contains the Next.js 14 frontend application for FreightPilot IQ. The application uses TypeScript, Tailwind CSS, and shadcn/ui components.

## 📁 Directory Structure

### Core Files (DO NOT MODIFY)
- `package.json` - Dependencies and scripts
- `next.config.js` - Next.js configuration
- `tailwind.config.js` - Tailwind CSS configuration
- `tsconfig.json` - TypeScript configuration

### App Directory (`app/`)
- `layout.tsx` - Root layout with providers
- `page.tsx` - Landing page
- `globals.css` - Global styles

### TODO: Create Missing Components and Pages

#### Authentication Pages
```
app/(auth)/
├── login/
│   └── page.tsx             # TODO: Create login page
├── register/
│   └── page.tsx             # TODO: Create registration page
└── forgot-password/
    └── page.tsx             # TODO: Create password reset page
```

#### Dashboard Pages
```
app/(dashboard)/
├── control-tower/
│   └── page.tsx             # TODO: Create main control tower interface
├── route-planner/
│   └── page.tsx             # TODO: Create route optimization interface
├── tender-board/
│   └── page.tsx             # TODO: Create carrier tendering interface
├── exception-workbench/
│   └── page.tsx             # TODO: Create exception handling interface
├── analytics/
│   └── page.tsx             # TODO: Create analytics dashboard
└── settings/
    └── page.tsx             # TODO: Create settings page
```

### Components Directory (`components/`)

#### UI Components (shadcn/ui)
```
components/ui/
├── button.tsx               # TODO: Create button component
├── card.tsx                 # TODO: Create card component
├── dialog.tsx               # TODO: Create dialog component
├── form.tsx                 # TODO: Create form components
├── input.tsx                # TODO: Create input component
├── select.tsx               # TODO: Create select component
├── table.tsx                # TODO: Create table component
├── toast.tsx                # TODO: Create toast component
├── badge.tsx                # TODO: Create badge component
├── tabs.tsx                 # TODO: Create tabs component
├── dropdown-menu.tsx        # TODO: Create dropdown menu component
├── tooltip.tsx              # TODO: Create tooltip component
└── ...                      # TODO: Add more UI components as needed
```

#### Providers
```
components/providers/
├── theme-provider.tsx       # TODO: Create theme provider
├── auth-provider.tsx        # TODO: Create authentication provider
└── websocket-provider.tsx   # TODO: Create WebSocket provider
```

#### Feature Components
```
components/features/
├── control-tower/
│   ├── shipment-list.tsx    # TODO: Create shipment list component
│   ├── route-map.tsx        # TODO: Create route map component
│   ├── exception-alerts.tsx # TODO: Create exception alerts component
│   └── kpi-cards.tsx        # TODO: Create KPI cards component
├── route-planner/
│   ├── route-builder.tsx    # TODO: Create route builder component
│   ├── optimization-form.tsx # TODO: Create optimization form
│   └── route-visualizer.tsx # TODO: Create route visualizer
├── tender-board/
│   ├── tender-list.tsx      # TODO: Create tender list component
│   ├── carrier-cards.tsx    # TODO: Create carrier cards component
│   └── tender-form.tsx      # TODO: Create tender form
├── exception-workbench/
│   ├── exception-list.tsx   # TODO: Create exception list
│   ├── resolution-form.tsx  # TODO: Create resolution form
│   └── exception-details.tsx # TODO: Create exception details
├── analytics/
│   ├── kpi-charts.tsx       # TODO: Create KPI charts
│   ├── trend-graphs.tsx     # TODO: Create trend graphs
│   └── performance-metrics.tsx # TODO: Create performance metrics
└── maps/
    ├── map-container.tsx    # TODO: Create map container
    ├── route-layer.tsx      # TODO: Create route layer
    ├── vehicle-markers.tsx  # TODO: Create vehicle markers
    └── facility-markers.tsx # TODO: Create facility markers
```

#### Layout Components
```
components/layout/
├── header.tsx               # TODO: Create header component
├── sidebar.tsx              # TODO: Create sidebar navigation
├── navigation.tsx           # TODO: Create navigation component
└── footer.tsx               # TODO: Create footer component
```

#### Common Components
```
components/common/
├── loading.tsx              # TODO: Create loading component
├── error-boundary.tsx       # TODO: Create error boundary
├── status-badge.tsx         # TODO: Create status badge component
├── data-table.tsx           # TODO: Create data table component
├── search-input.tsx         # TODO: Create search input component
├── date-picker.tsx          # TODO: Create date picker component
└── ...                      # TODO: Add more common components
```

### Utilities and Hooks

#### Library Files (`lib/`)
```
lib/
├── utils.ts                 # TODO: Create utility functions
├── validations.ts           # TODO: Create Zod validation schemas
├── api.ts                   # TODO: Create API client configuration
├── websocket.ts             # TODO: Create WebSocket client
├── maps.ts                  # TODO: Create Mapbox integration
└── constants.ts             # TODO: Create application constants
```

#### Custom Hooks (`hooks/`)
```
hooks/
├── use-auth.ts              # TODO: Create authentication hook
├── use-websocket.ts         # TODO: Create WebSocket hook
├── use-maps.ts              # TODO: Create maps integration hook
├── use-shipments.ts         # TODO: Create shipment data hook
├── use-routes.ts            # TODO: Create route data hook
├── use-tenders.ts           # TODO: Create tender data hook
├── use-analytics.ts         # TODO: Create analytics data hook
└── ...                      # TODO: Add more custom hooks
```

### Types and Interfaces (`types/`)
```
types/
├── auth.ts                  # TODO: Create authentication types
├── shipment.ts              # TODO: Create shipment-related types
├── route.ts                 # TODO: Create route optimization types
├── tender.ts                # TODO: Create tendering types
├── analytics.ts             # TODO: Create analytics types
├── api.ts                   # TODO: Create API response types
└── common.ts                # TODO: Create common shared types
```

## 🎨 Design System

### Color Palette
- Primary: Blue (#3B82F6)
- Success: Green (#10B981)
- Warning: Yellow (#F59E0B)
- Error: Red (#EF4444)
- Info: Blue (#3B82F6)

### Status Colors
- Planned: Gray (#6B7280)
- Active: Blue (#3B82F6)
- Completed: Green (#10B981)
- Delayed: Yellow (#F59E0B)
- Exception: Red (#EF4444)

### Typography
- Font Family: Inter
- Headings: Font weight 600-700
- Body: Font weight 400-500
- Monospace: JetBrains Mono

## 🔧 Development Guidelines

### Component Structure
1. Use TypeScript for all components
2. Implement proper prop interfaces
3. Add JSDoc comments for complex components
4. Use React.memo for performance optimization where needed
5. Implement proper error boundaries

### State Management
1. Use Zustand for global state
2. Use React Query for server state
3. Use local state for component-specific state
4. Implement optimistic updates for better UX

### API Integration
1. Use the API client in `lib/api.ts`
2. Implement proper error handling
3. Use React Query for caching and synchronization
4. Implement loading states and error states

### WebSocket Integration
1. Use the WebSocket client in `lib/websocket.ts`
2. Implement real-time updates for:
   - Shipment status changes
   - Route updates
   - Exception alerts
   - Vehicle positions

### Maps Integration
1. Use Mapbox GL JS for maps
2. Implement custom map layers for:
   - Routes
   - Vehicle positions
   - Facility locations
   - Geofences

### Accessibility
1. Follow WCAG 2.1 AA guidelines
2. Implement proper ARIA labels
3. Ensure keyboard navigation
4. Add screen reader support
5. Use proper color contrast ratios

### Performance
1. Implement code splitting
2. Use dynamic imports for heavy components
3. Optimize images and assets
4. Implement proper caching strategies
5. Monitor bundle size

## 🚀 Getting Started

1. Install dependencies:
   ```bash
   npm install
   ```

2. Set up environment variables:
   ```bash
   cp .env.example .env.local
   ```

3. Start development server:
   ```bash
   npm run dev
   ```

4. Run tests:
   ```bash
   npm test
   ```

## 📝 TODO Checklist

### High Priority
- [ ] Create authentication pages (login, register, forgot-password)
- [ ] Create dashboard layout with navigation
- [ ] Implement authentication provider
- [ ] Create basic UI components (button, card, input, etc.)
- [ ] Set up API client and WebSocket connection
- [ ] Create control tower interface

### Medium Priority
- [ ] Create route planner interface
- [ ] Create tender board interface
- [ ] Create exception workbench
- [ ] Implement maps integration
- [ ] Create analytics dashboard

### Low Priority
- [ ] Add advanced filtering and search
- [ ] Implement data export functionality
- [ ] Add user preferences and settings
- [ ] Create mobile responsive design
- [ ] Add offline support

## 🔗 Related Files

- `docs/API_SPEC.md` - API documentation
- `docs/CLAUDE.md` - AI collaboration guidelines
- `backend/` - Backend API implementation

## 📞 Support

For questions or issues, refer to:
1. `docs/CLAUDE.md` for AI collaboration guidelines
2. `docs/API_SPEC.md` for API documentation
3. Project maintainers for technical questions
